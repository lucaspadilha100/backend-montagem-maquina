from datetime import datetime
from pydantic import BaseModel, field_serializer


class MachineCreate(BaseModel):
    numero: str
    empresa: str | None = None
    cidade: str | None = None
    estado: str | None = None


class MachineUpdate(BaseModel):
    numero: str | None = None
    empresa: str | None = None
    cidade: str | None = None
    estado: str | None = None
    status: str | None = None
    ultima_manutencao: datetime | None = None


class MachineOut(BaseModel):
    id: int
    numero: str
    empresa: str | None
    cidade: str | None
    estado: str | None
    data_cadastro: datetime
    status: str
    ultima_manutencao: datetime | None

    model_config = {"from_attributes": True}

    @field_serializer("ultima_manutencao")
    def serialize_ultima_manutencao(self, value: datetime | None) -> str:
        if value is None:
            return "sem registro"
        return value.isoformat()
