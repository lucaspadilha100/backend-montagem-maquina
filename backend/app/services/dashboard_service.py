from sqlalchemy.orm import Session
from sqlalchemy import func

from app.db.models import Assembly, Machine, Test, StepError
from app.domain.etapas import TOTAL_ETAPAS, get_nome_etapa
from app.schemas.dashboard import (
    DashboardSummary,
    StepErrorCount,
    AssemblyInProgress,
)


def get_summary(db: Session) -> DashboardSummary:
    counts = (
        db.query(Machine.status, func.count(Machine.id))
        .group_by(Machine.status)
        .all()
    )
    status_map = {s: c for s, c in counts}
    total = sum(status_map.values())

    return DashboardSummary(
        total=total,
        em_montagem=status_map.get("em_montagem", 0),
        aguardando_teste=status_map.get("aguardando_teste", 0),
        aprovadas=status_map.get("aprovado", 0),
        reprovadas=status_map.get("reprovado", 0),
        retrabalho=status_map.get("retrabalho", 0),
    )


def get_errors_by_step(db: Session) -> list[StepErrorCount]:
    rows = (
        db.query(StepError.etapa, func.count(StepError.id).label("qty"))
        .group_by(StepError.etapa)
        .order_by(func.count(StepError.id).desc())
        .all()
    )
    return [StepErrorCount(etapa=r.etapa, quantidade=r.qty) for r in rows]


def get_tests_history(db: Session) -> list[dict]:
    rows = (
        db.query(Test, Assembly, Machine)
        .join(Assembly, Test.assembly_id == Assembly.id)
        .join(Machine, Assembly.machine_id == Machine.id)
        .order_by(Test.id.desc())
        .all()
    )
    result = []
    for test, assembly, machine in rows:
        result.append({
            "test_id": test.id,
            "assembly_id": assembly.id,
            "machine_id": machine.id,
            "numero_maquina": machine.numero,
            "empresa": machine.empresa,
            "cidade": machine.cidade,
            "estado": machine.estado,
            "operador": assembly.operador,
            "testador": test.testador,
            "resultado": test.resultado,
            "observacao": test.observacao,
            "data_teste": test.data_teste.isoformat(),
        })
    return result


def get_assemblies_in_progress(db: Session) -> list[AssemblyInProgress]:
    rows = (
        db.query(Assembly, Machine)
        .join(Machine, Assembly.machine_id == Machine.id)
        .filter(Assembly.status == "em_montagem")
        .order_by(Assembly.id.desc())
        .all()
    )
    result = []
    for assembly, machine in rows:
        etapa = assembly.etapa_atual
        proxima_num = etapa + 1
        proxima_nome = get_nome_etapa(proxima_num) if proxima_num <= TOTAL_ETAPAS else None
        pct = int((etapa / TOTAL_ETAPAS) * 100)
        result.append(AssemblyInProgress(
            assembly_id=assembly.id,
            machine_id=machine.id,
            numero_maquina=machine.numero,
            empresa=machine.empresa,
            cidade=machine.cidade,
            estado=machine.estado,
            operador=assembly.operador,
            etapa_atual=etapa,
            total_etapas=TOTAL_ETAPAS,
            percentual=pct,
            proxima_etapa_nome=proxima_nome,
        ))
    return result
