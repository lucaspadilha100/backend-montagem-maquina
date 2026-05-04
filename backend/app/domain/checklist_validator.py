"""
Validação do checklist recebido para uma etapa.
Toda a regra de negócio de checklist fica aqui, desacoplada do router.
"""
from app.domain.etapas import get_etapa_by_numero


class ChecklistValidationError(Exception):
    def __init__(self, detail: str):
        self.detail = detail
        super().__init__(detail)


def validar_checklist_etapa(etapa_numero: int, checklist_data: dict) -> None:
    """
    Valida o payload de checklist para uma etapa específica.
    Levanta ChecklistValidationError se inválido.

    Para etapas com 'itens': espera checklist_data[chave] = [bool, ...]
    Para etapas com 'checklist' + 'verificacao': espera checklist_data[chave] = {
        "checklist": [bool, ...],
        "resultado": "Sim" | "Não",
        "acoes": [bool, ...],          # só necessário quando resultado == "Não"
        "revalidacao": "Sim" | "Não"   # só necessário quando resultado == "Não"
    }
    """
    etapa = get_etapa_by_numero(etapa_numero)
    if etapa is None:
        raise ChecklistValidationError(f"Etapa {etapa_numero} não existe.")

    chave = f"etapa_{etapa_numero}"

    if chave not in checklist_data:
        raise ChecklistValidationError(
            f"Chave '{chave}' ausente no checklist enviado."
        )

    dados = checklist_data[chave]

    # ── Etapa com itens simples ──────────────────────────
    if "itens" in etapa:
        if not isinstance(dados, list):
            raise ChecklistValidationError(
                f"Para etapas com itens simples, '{chave}' deve ser uma lista de booleanos."
            )
        esperado = len(etapa["itens"])
        if len(dados) != esperado:
            raise ChecklistValidationError(
                f"'{chave}' tem {len(dados)} itens, mas a etapa exige {esperado}."
            )
        if not all(isinstance(v, bool) for v in dados):
            raise ChecklistValidationError(
                f"Todos os valores em '{chave}' devem ser booleanos."
            )
        if not all(dados):
            raise ChecklistValidationError(
                f"Todos os {esperado} itens da etapa {etapa_numero} devem estar marcados para avançar."
            )

    # ── Etapa com verificação obrigatória ────────────────
    elif "checklist" in etapa and "verificacao" in etapa:
        if not isinstance(dados, dict):
            raise ChecklistValidationError(
                f"Para etapas com verificação, '{chave}' deve ser um objeto."
            )

        checklist_items = dados.get("checklist", [])
        resultado = dados.get("resultado", "")
        acoes = dados.get("acoes", [])
        revalidacao = dados.get("revalidacao", "")

        # Valida itens do checklist
        esperado = len(etapa["checklist"])
        if len(checklist_items) != esperado:
            raise ChecklistValidationError(
                f"'{chave}.checklist' tem {len(checklist_items)} itens, esperado {esperado}."
            )
        if not all(isinstance(v, bool) for v in checklist_items):
            raise ChecklistValidationError(
                f"Todos os valores em '{chave}.checklist' devem ser booleanos."
            )
        if not all(checklist_items):
            raise ChecklistValidationError(
                f"Todos os itens do checklist da etapa {etapa_numero} devem ser marcados."
            )

        # Valida resultado
        if resultado not in ("Sim", "Não"):
            raise ChecklistValidationError(
                f"'{chave}.resultado' deve ser 'Sim' ou 'Não'. Recebido: '{resultado}'."
            )

        if resultado == "Sim":
            return  # Verificação aprovada, pode avançar

        # resultado == "Não" → exige ações e revalidação positiva
        esperado_acoes = len(etapa["verificacao"]["acoes_se_nao"])
        if len(acoes) != esperado_acoes:
            raise ChecklistValidationError(
                f"'{chave}.acoes' tem {len(acoes)} itens, esperado {esperado_acoes}."
            )
        if not all(isinstance(v, bool) for v in acoes):
            raise ChecklistValidationError(
                f"Todos os valores em '{chave}.acoes' devem ser booleanos."
            )
        if not all(acoes):
            raise ChecklistValidationError(
                "Todas as ações corretivas devem ser concluídas antes de avançar."
            )

        if revalidacao not in ("Sim", "Não"):
            raise ChecklistValidationError(
                f"'{chave}.revalidacao' deve ser 'Sim' ou 'Não'. Recebido: '{revalidacao}'."
            )
        if revalidacao != "Sim":
            raise ChecklistValidationError(
                "A revalidação após correção deve ser 'Sim' para avançar a etapa."
            )

    else:
        raise ChecklistValidationError(
            f"Estrutura da etapa {etapa_numero} desconhecida (sem 'itens' nem 'checklist')."
        )
