from pydantic import BaseModel


class VerificacaoOut(BaseModel):
    pergunta: str
    acoes_se_nao: list[str]
    revalidacao: str


class StepOut(BaseModel):
    numero: int
    nome: str
    objetivo: str
    instrucao: str
    itens: list[str] | None = None
    checklist: list[str] | None = None
    verificacao: VerificacaoOut | None = None
    observacao: str
    erro_comum: str
    critica: bool
    alerta: str | None = None
