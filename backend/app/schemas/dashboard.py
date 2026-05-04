from pydantic import BaseModel


class DashboardSummary(BaseModel):
    total: int
    em_montagem: int
    aguardando_teste: int
    aprovadas: int
    reprovadas: int
    retrabalho: int


class StepErrorCount(BaseModel):
    etapa: str
    quantidade: int


class AssemblyInProgress(BaseModel):
    assembly_id: int
    machine_id: int
    numero_maquina: str
    empresa: str | None
    cidade: str | None
    estado: str | None
    operador: str
    etapa_atual: int
    total_etapas: int
    percentual: int
    proxima_etapa_nome: str | None
