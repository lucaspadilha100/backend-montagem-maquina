from fastapi import APIRouter

from app.domain.etapas import ETAPAS, TOTAL_ETAPAS
from app.schemas.step import StepOut

router = APIRouter(prefix="/steps", tags=["Steps"])


@router.get("", response_model=list[StepOut])
def list_steps():
    """
    Retorna todas as etapas do checklist de montagem.
    O frontend React deve consumir este endpoint para montar o checklist
    dinamicamente, sem depender de dados mockados.
    """
    return [
        StepOut(
            numero=e["numero"],
            nome=e["nome"],
            objetivo=e["objetivo"],
            instrucao=e["instrucao"],
            itens=e.get("itens"),
            checklist=e.get("checklist"),
            verificacao=e.get("verificacao"),
            observacao=e["observacao"],
            erro_comum=e["erro_comum"],
            critica=e["critica"],
            alerta=e.get("alerta"),
        )
        for e in ETAPAS
    ]


@router.get("/total", tags=["Steps"])
def total_steps():
    """Retorna o número total de etapas."""
    return {"total_etapas": TOTAL_ETAPAS}
