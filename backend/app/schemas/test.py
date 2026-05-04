from datetime import datetime
from pydantic import BaseModel


class StepErrorIn(BaseModel):
    etapa: str
    descricao: str


class TestCreate(BaseModel):
    assembly_id: int
    testador: str
    resultado: str  # aprovado | reprovado | retrabalho
    observacao: str | None = None
    step_errors: list[StepErrorIn] = []


class StepErrorOut(BaseModel):
    id: int
    test_id: int
    etapa: str
    descricao: str
    data_registro: datetime

    model_config = {"from_attributes": True}


class TestOut(BaseModel):
    id: int
    assembly_id: int
    testador: str
    resultado: str
    observacao: str | None
    data_teste: datetime
    step_errors: list[StepErrorOut] = []

    model_config = {"from_attributes": True}
