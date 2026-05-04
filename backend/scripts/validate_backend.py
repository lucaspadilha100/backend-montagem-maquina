#!/usr/bin/env python
"""
Validador do backend — Controle de Montagem.
Uso: python scripts/validate_backend.py
"""

import sys
import os

# Permite importar app.* a partir da raiz do projeto
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

PASS = "OK"
FAIL = "FALHA"
results = []


def check(label: str, condition: bool):
    status = PASS if condition else FAIL
    results.append((label, status))
    marker = "✓" if condition else "✗"
    print(f"  {marker} [{status}] {label}")


# ─────────────────────────────────────────────
# 1. Arquivos principais
# ─────────────────────────────────────────────
print("\n── Arquivos obrigatórios ──")
required_files = [
    "app/main.py",
    "app/db/models.py",
    "app/domain/etapas.py",
    "app/domain/checklist_validator.py",
    "app/routers/machines.py",
    "app/routers/assemblies.py",
    "app/routers/tests.py",
    "app/routers/dashboard.py",
    "app/routers/steps.py",
    "app/services/machine_service.py",
    "app/services/assembly_service.py",
    "app/services/test_service.py",
    "app/services/dashboard_service.py",
    "requirements.txt",
    ".env.example",
]
for f in required_files:
    check(f, os.path.isfile(f))

# ─────────────────────────────────────────────
# 2. Total de etapas
# ─────────────────────────────────────────────
print("\n── Etapas ──")
try:
    from app.domain.etapas import ETAPAS, TOTAL_ETAPAS
    check("Existem exatamente 14 etapas", TOTAL_ETAPAS == 14)
    check("ETAPAS == len(ETAPAS)", TOTAL_ETAPAS == len(ETAPAS))
except Exception as e:
    check(f"Importação de etapas falhou: {e}", False)
    ETAPAS = []

# ─────────────────────────────────────────────
# 3. Campos obrigatórios em cada etapa
# ─────────────────────────────────────────────
print("\n── Campos por etapa ──")
campos_obrigatorios = ["numero", "nome", "objetivo", "instrucao", "observacao", "erro_comum", "critica", "alerta"]
for etapa in ETAPAS:
    nome = etapa.get("nome", f"numero={etapa.get('numero')}")
    tem_itens = "itens" in etapa or "checklist" in etapa
    check(f"Etapa '{nome}' — tem itens ou checklist", tem_itens)
    for campo in campos_obrigatorios:
        check(f"Etapa '{nome}' — campo '{campo}' presente", campo in etapa)

# ─────────────────────────────────────────────
# 4. /steps registrado no main.py
# ─────────────────────────────────────────────
print("\n── Rotas ──")
try:
    from app.main import app
    paths = [r.path for r in app.routes]
    check("GET /steps registrado", "/steps" in paths)
    check("POST /assemblies/start registrado", "/assemblies/start" in paths)
    check("GET /assemblies/in-progress registrado", "/assemblies/in-progress" in paths)
    check("GET /assemblies/waiting-test registrado", "/assemblies/waiting-test" in paths)
    check("POST /tests registrado", "/tests" in paths)
    check("GET /dashboard/summary registrado", "/dashboard/summary" in paths)
    check("GET /dashboard/assemblies-in-progress registrado", "/dashboard/assemblies-in-progress" in paths)
except Exception as e:
    check(f"Importação do app falhou: {e}", False)

# ─────────────────────────────────────────────
# 5. Checklist validator funcional
# ─────────────────────────────────────────────
print("\n── Checklist Validator ──")
try:
    from app.domain.checklist_validator import validar_checklist_etapa, ChecklistValidationError
    # Etapa 1 tem 5 itens simples
    try:
        validar_checklist_etapa(1, {"etapa_1": [True] * 5})
        check("Etapa 1 válida com 5 True", True)
    except ChecklistValidationError:
        check("Etapa 1 válida com 5 True", False)

    try:
        validar_checklist_etapa(1, {"etapa_1": [False] + [True] * 4})
        check("Etapa 1 rejeita item False", False)
    except ChecklistValidationError:
        check("Etapa 1 rejeita item False", True)
except Exception as e:
    check(f"Importação do validator falhou: {e}", False)

# ─────────────────────────────────────────────
# 6. Serialização de ultima_manutencao
# ─────────────────────────────────────────────
print("\n── Schema MachineOut ──")
try:
    from app.schemas.machine import MachineOut
    from datetime import datetime
    # Simula objeto com ultima_manutencao = None
    raw = {
        "id": 1, "numero": "X", "empresa": None, "cidade": None, "estado": None,
        "data_cadastro": datetime.utcnow(), "status": "cadastrada", "ultima_manutencao": None
    }
    out = MachineOut(**raw)
    serialized = out.model_dump()
    check("ultima_manutencao None serializa como 'sem registro'",
          out.model_dump(mode="json")["ultima_manutencao"] == "sem registro")
except Exception as e:
    check(f"Erro ao verificar MachineOut: {e}", False)

# ─────────────────────────────────────────────
# Resumo final
# ─────────────────────────────────────────────
total = len(results)
aprovadas = sum(1 for _, s in results if s == PASS)
reprovadas = total - aprovadas

print(f"\n{'─'*50}")
print(f"  Resultado final: {aprovadas}/{total} aprovadas | {reprovadas} reprovadas")
if reprovadas == 0:
    print("  ✅ Backend validado com sucesso!\n")
    sys.exit(0)
else:
    print("  ❌ Existem falhas a corrigir.\n")
    sys.exit(1)
