from datetime import datetime
from pydantic import BaseModel


class AssemblyStart(BaseModel):
    machine_id: int
    operador: str


class AssemblyAdvance(BaseModel):
    checklist: dict  # checklist_data validado por checklist_validator


class AssemblyOut(BaseModel):
    id: int
    machine_id: int
    operador: str
    data_inicio: datetime
    status: str
    etapa_atual: int
    checklist_json: dict | None

    model_config = {"from_attributes": True}


class AssemblyRich(BaseModel):
    """
    Schema enriquecido para listagens usadas pelo frontend.
    Inclui dados da máquina para evitar múltiplas chamadas.
    Usado em: GET /assemblies/in-progress, GET /assemblies/waiting-test
    """
    assembly_id: int
    machine_id: int
    numero_maquina: str
    empresa: str | None
    cidade: str | None
    estado: str | None
    operador: str
    status: str
    data_inicio: datetime
    etapa_atual: int
    total_etapas: int
    percentual: int
    proxima_etapa_nome: str | None
