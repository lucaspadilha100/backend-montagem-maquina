from datetime import datetime
from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.db.models import Assembly, Machine
from app.schemas.assembly import AssemblyStart, AssemblyAdvance, AssemblyRich
from app.domain.etapas import TOTAL_ETAPAS, get_nome_etapa
from app.domain.checklist_validator import validar_checklist_etapa, ChecklistValidationError

STATUS_EM_MONTAGEM = "em_montagem"
STATUS_AGUARDANDO_TESTE = "aguardando_teste"


def _build_rich(assembly: Assembly, machine: Machine) -> AssemblyRich:
    etapa = assembly.etapa_atual
    proxima_num = etapa + 1
    proxima_nome = get_nome_etapa(proxima_num) if proxima_num <= TOTAL_ETAPAS else None
    pct = int((etapa / TOTAL_ETAPAS) * 100)
    return AssemblyRich(
        assembly_id=assembly.id,
        machine_id=machine.id,
        numero_maquina=machine.numero,
        empresa=machine.empresa,
        cidade=machine.cidade,
        estado=machine.estado,
        operador=assembly.operador,
        status=assembly.status,
        data_inicio=assembly.data_inicio,
        etapa_atual=etapa,
        total_etapas=TOTAL_ETAPAS,
        percentual=pct,
        proxima_etapa_nome=proxima_nome,
    )


def start_assembly(db: Session, data: AssemblyStart) -> Assembly:
    machine = db.query(Machine).filter(Machine.id == data.machine_id).first()
    if not machine:
        raise HTTPException(
            status_code=404,
            detail=f"Máquina {data.machine_id} não encontrada. Cadastre a máquina antes de iniciar uma montagem."
        )

    assembly = Assembly(
        machine_id=data.machine_id,
        operador=data.operador,
        status=STATUS_EM_MONTAGEM,
        etapa_atual=0,
        checklist_json={},
    )
    db.add(assembly)
    db.commit()
    db.refresh(assembly)
    return assembly


def get_assembly(db: Session, assembly_id: int) -> Assembly:
    assembly = db.query(Assembly).filter(Assembly.id == assembly_id).first()
    if not assembly:
        raise HTTPException(status_code=404, detail=f"Montagem {assembly_id} não encontrada.")
    return assembly


def list_in_progress(db: Session) -> list[AssemblyRich]:
    rows = (
        db.query(Assembly, Machine)
        .join(Machine, Assembly.machine_id == Machine.id)
        .filter(Assembly.status == STATUS_EM_MONTAGEM)
        .order_by(Assembly.id.desc())
        .all()
    )
    return [_build_rich(a, m) for a, m in rows]


def list_waiting_test(db: Session) -> list[AssemblyRich]:
    rows = (
        db.query(Assembly, Machine)
        .join(Machine, Assembly.machine_id == Machine.id)
        .filter(Assembly.status == STATUS_AGUARDANDO_TESTE)
        .order_by(Assembly.id.desc())
        .all()
    )
    return [_build_rich(a, m) for a, m in rows]


def advance_step(db: Session, assembly_id: int, data: AssemblyAdvance) -> Assembly:
    assembly = get_assembly(db, assembly_id)

    if assembly.status != STATUS_EM_MONTAGEM:
        raise HTTPException(
            status_code=400,
            detail=f"Montagem está com status '{assembly.status}' e não pode avançar etapas."
        )

    if assembly.etapa_atual >= TOTAL_ETAPAS:
        raise HTTPException(
            status_code=400,
            detail="Todas as etapas já foram concluídas. Montagem aguardando teste."
        )

    etapa_numero = assembly.etapa_atual + 1  # etapas são 1-indexed

    try:
        validar_checklist_etapa(etapa_numero, data.checklist)
    except ChecklistValidationError as e:
        raise HTTPException(status_code=422, detail=e.detail)

    checklist_atual = assembly.checklist_json or {}
    checklist_atual.update(data.checklist)

    nova_etapa = assembly.etapa_atual + 1
    novo_status = STATUS_AGUARDANDO_TESTE if nova_etapa >= TOTAL_ETAPAS else STATUS_EM_MONTAGEM

    assembly.checklist_json = checklist_atual
    assembly.etapa_atual = nova_etapa
    assembly.status = novo_status

    # Ao concluir todas as etapas: atualiza status e ultima_manutencao da Machine
    if novo_status == STATUS_AGUARDANDO_TESTE:
        machine = db.query(Machine).filter(Machine.id == assembly.machine_id).first()
        if machine:
            machine.status = STATUS_AGUARDANDO_TESTE
            machine.ultima_manutencao = datetime.utcnow()

    db.commit()
    db.refresh(assembly)
    return assembly
