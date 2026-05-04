from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.db.models import Assembly, Test, StepError, Machine
from app.schemas.test import TestCreate

STATUS_APROVADO   = "aprovado"
STATUS_REPROVADO  = "reprovado"
STATUS_RETRABALHO = "retrabalho"

RESULTADOS_VALIDOS = {STATUS_APROVADO, STATUS_REPROVADO, STATUS_RETRABALHO}


def create_test(db: Session, data: TestCreate) -> Test:
    assembly = db.query(Assembly).filter(Assembly.id == data.assembly_id).first()
    if not assembly:
        raise HTTPException(
            status_code=404,
            detail=f"Montagem {data.assembly_id} não encontrada.",
        )

    if assembly.status != "aguardando_teste":
        raise HTTPException(
            status_code=400,
            detail=(
                f"Montagem está com status '{assembly.status}'. "
                "Apenas montagens com status 'aguardando_teste' podem ser testadas."
            ),
        )

    if data.resultado not in RESULTADOS_VALIDOS:
        raise HTTPException(
            status_code=422,
            detail=f"Resultado inválido: '{data.resultado}'. Use: aprovado, reprovado ou retrabalho.",
        )

    if data.resultado in (STATUS_REPROVADO, STATUS_RETRABALHO) and not data.observacao:
        raise HTTPException(
            status_code=422,
            detail="Observação obrigatória para resultado reprovado ou retrabalho.",
        )

    test = Test(
        assembly_id=data.assembly_id,
        testador=data.testador,
        resultado=data.resultado,
        observacao=data.observacao,
    )
    db.add(test)
    db.flush()  # gera test.id antes de adicionar step_errors

    for err in data.step_errors:
        if err.descricao:
            db.add(StepError(
                test_id=test.id,
                etapa=err.etapa,
                descricao=err.descricao,
            ))

    # Atualiza status da Assembly
    assembly.status = data.resultado

    # Atualiza status da Machine
    machine = db.query(Machine).filter(Machine.id == assembly.machine_id).first()
    if machine:
        machine.status = data.resultado

    db.commit()
    db.refresh(test)
    return test


def list_tests(db: Session) -> list[Test]:
    return db.query(Test).order_by(Test.id.desc()).all()


def get_test(db: Session, test_id: int) -> Test:
    test = db.query(Test).filter(Test.id == test_id).first()
    if not test:
        raise HTTPException(status_code=404, detail=f"Teste {test_id} não encontrado.")
    return test
