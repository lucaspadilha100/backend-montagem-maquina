# ⚙️ Controle de Montagem — Backend API

Backend FastAPI para gestão de montagem e testes de máquinas.

---

## Estrutura de Pastas

```
backend/
├── app/
│   ├── main.py                     # Entrypoint FastAPI, CORS, routers
│   ├── core/
│   │   └── config.py               # Settings via variável de ambiente
│   ├── db/
│   │   ├── database.py             # Engine, SessionLocal, Base, get_db
│   │   └── models.py               # Machine, Assembly, Test, StepError
│   ├── schemas/
│   │   ├── machine.py              # MachineCreate, MachineUpdate, MachineOut
│   │   ├── assembly.py             # AssemblyStart, AssemblyAdvance, AssemblyOut, AssemblyRich
│   │   ├── test.py                 # TestCreate, TestOut, StepErrorOut
│   │   ├── dashboard.py            # DashboardSummary, StepErrorCount, AssemblyInProgress
│   │   └── step.py                 # StepOut, VerificacaoOut  ← NOVO
│   ├── services/
│   │   ├── machine_service.py
│   │   ├── assembly_service.py
│   │   ├── test_service.py
│   │   └── dashboard_service.py
│   ├── routers/
│   │   ├── machines.py
│   │   ├── assemblies.py
│   │   ├── tests.py
│   │   ├── dashboard.py
│   │   └── steps.py                # /steps  ← NOVO
│   └── domain/
│       ├── etapas.py               # 14 etapas de montagem
│       └── checklist_validator.py
├── alembic/
│   └── versions/
├── scripts/
│   └── validate_backend.py         # Validador automático  ← NOVO
├── alembic.ini
├── requirements.txt
├── .env.example
└── README.md
```

---

## Como Rodar

```bash
cd backend
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Acesse: **http://localhost:8000/docs**

---

## Validar o backend antes de subir

```bash
python scripts/validate_backend.py
```

Saída esperada:
```
Resultado final: 153/153 aprovadas | 0 reprovadas
✅ Backend validado com sucesso!
```

---

## Migrações com Alembic

```bash
alembic revision --autogenerate -m "descrição"
alembic upgrade head
```

---

## Trocar para PostgreSQL / Supabase

Edite `.env`:
```env
DATABASE_URL=postgresql://user:password@host:5432/dbname
```

---

## Endpoints

### 📋 Steps

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/steps` | Lista todas as 14 etapas |
| GET | `/steps/total` | Retorna o total de etapas |

**Como o frontend deve consumir:**
1. Chamar `GET /steps` na inicialização e guardar em estado global
2. Usar `etapa_atual` da montagem como índice
3. Se a etapa tem `itens` → checklist simples (lista de bool)
4. Se tem `checklist` + `verificacao` → checklist com verificação obrigatória

Exemplo resposta — etapa simples:
```json
{
  "numero": 1, "nome": "Estrutura", "critica": false, "alerta": null,
  "itens": ["Carcaça posicionada corretamente (deitada)", "..."],
  "checklist": null, "verificacao": null
}
```

Exemplo resposta — etapa com verificação:
```json
{
  "numero": 5, "nome": "Dissipador / Ventilador", "critica": true, "alerta": "nao_avancar",
  "itens": null,
  "checklist": ["Cabos do dissipador conectados na placa antes da fixação", "..."],
  "verificacao": {
    "pergunta": "A ventoinha gira livremente?",
    "acoes_se_nao": ["Ajustar fixação do dissipador", "..."],
    "revalidacao": "Após a correção, a ventoinha gira livremente agora?"
  }
}
```

---

### 🔩 Máquinas

| Método | Rota | Descrição |
|--------|------|-----------|
| POST | `/machines` | Cadastrar máquina |
| GET | `/machines` | Listar máquinas |
| GET | `/machines/{id}` | Buscar por ID |
| PUT | `/machines/{id}` | Atualizar |
| GET | `/machines/{id}/assemblies` | Histórico de montagens |
| GET | `/machines/{id}/tests` | Histórico de testes |

**Campo `ultima_manutencao`:**
- Retorna `"sem registro"` quando `NULL` no banco (não retorna `null`)
- É atualizado automaticamente quando a montagem conclui todas as etapas
- O banco armazena `NULL` — a conversão é feita na serialização

```json
{
  "id": 1, "numero": "MAQ-2025-001", "empresa": "Acme",
  "cidade": "Natal", "estado": "RN",
  "data_cadastro": "2025-01-15T10:30:00",
  "status": "aguardando_teste",
  "ultima_manutencao": "sem registro"
}
```

---

### 🔧 Montagens

| Método | Rota | Descrição |
|--------|------|-----------|
| POST | `/assemblies/start` | Iniciar montagem |
| GET | `/assemblies/in-progress` | Em andamento (dados ricos) |
| GET | `/assemblies/waiting-test` | Aguardando teste (dados ricos) |
| GET | `/assemblies/{id}` | Detalhes |
| POST | `/assemblies/{id}/advance` | Avançar etapa |

`in-progress` e `waiting-test` retornam `AssemblyRich` — dados da máquina embutidos:
```json
{
  "assembly_id": 3, "machine_id": 1,
  "numero_maquina": "MAQ-2025-001", "empresa": "Acme",
  "cidade": "Natal", "estado": "RN",
  "operador": "Montador 1", "status": "em_montagem",
  "data_inicio": "2025-01-20T08:00:00",
  "etapa_atual": 7, "total_etapas": 14,
  "percentual": 50, "proxima_etapa_nome": "Conexões Gerais"
}
```

---

### 🧪 Testes

| Método | Rota | Descrição |
|--------|------|-----------|
| POST | `/tests` | Registrar resultado |
| GET | `/tests` | Listar testes |
| GET | `/tests/{id}` | Detalhes |

---

### 📊 Dashboard

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/dashboard/summary` | Totais por status |
| GET | `/dashboard/errors-by-step` | Etapas com mais erros |
| GET | `/dashboard/tests-history` | Histórico de testes |
| GET | `/dashboard/assemblies-in-progress` | Em andamento com progresso |

---

## Exemplos de Chamadas

```bash
# Cadastrar máquina
curl -X POST http://localhost:8000/machines \
  -H "Content-Type: application/json" \
  -d '{"numero": "MAQ-2025-001", "empresa": "Acme", "cidade": "Natal", "estado": "RN"}'

# Iniciar montagem
curl -X POST http://localhost:8000/assemblies/start \
  -H "Content-Type: application/json" \
  -d '{"machine_id": 1, "operador": "Montador 1"}'

# Avançar etapa simples (etapa 1 — 5 itens)
curl -X POST http://localhost:8000/assemblies/1/advance \
  -H "Content-Type: application/json" \
  -d '{"checklist": {"etapa_1": [true, true, true, true, true]}}'

# Avançar etapa com verificação — Sim (etapa 5 — 4 itens)
curl -X POST http://localhost:8000/assemblies/1/advance \
  -H "Content-Type: application/json" \
  -d '{"checklist": {"etapa_5": {"checklist": [true,true,true,true], "resultado": "Sim", "acoes": [], "revalidacao": ""}}}'

# Avançar etapa com verificação — Não + revalidação (etapa 5)
curl -X POST http://localhost:8000/assemblies/1/advance \
  -H "Content-Type: application/json" \
  -d '{"checklist": {"etapa_5": {"checklist": [true,true,true,true], "resultado": "Não", "acoes": [true,true,true], "revalidacao": "Sim"}}}'

# Registrar teste aprovado
curl -X POST http://localhost:8000/tests \
  -H "Content-Type: application/json" \
  -d '{"assembly_id": 1, "testador": "Testador 1", "resultado": "aprovado"}'

# Registrar teste reprovado com erros por etapa
curl -X POST http://localhost:8000/tests \
  -H "Content-Type: application/json" \
  -d '{
    "assembly_id": 2, "testador": "Testador 2", "resultado": "reprovado",
    "observacao": "Ventoinha travando após 10 minutos.",
    "step_errors": [
      {"etapa": "Dissipador / Ventilador", "descricao": "Cabo encostando na hélice"}
    ]
  }'
```

---

## Regras de Negócio

- Montagem só inicia para máquinas cadastradas
- Checklist validado antes de avançar — 422 com mensagem clara se inválido
- Ao concluir 14 etapas: status → `aguardando_teste` + `ultima_manutencao` atualizado
- Teste exige montagem com status `aguardando_teste`
- `reprovado` e `retrabalho` exigem `observacao`

---

## Status Possíveis

| Status | Contexto |
|--------|----------|
| `cadastrada` | Machine recém cadastrada |
| `em_montagem` | Durante montagem |
| `aguardando_teste` | Etapas concluídas |
| `aprovado` | Passou no teste |
| `reprovado` | Reprovado |
| `retrabalho` | Precisa retrabalho |

---

## Checklist de Validação Manual

```bash
python scripts/validate_backend.py
uvicorn app.main:app --reload
```

No Swagger (http://localhost:8000/docs):
- [ ] `GET /steps` — 14 etapas
- [ ] `GET /steps/total` — `{"total_etapas": 14}`
- [ ] `POST /machines` — cria máquina
- [ ] `GET /machines` — `ultima_manutencao` como `"sem registro"`
- [ ] `POST /assemblies/start` — inicia montagem
- [ ] `GET /assemblies/in-progress` — dados da máquina embutidos
- [ ] `GET /assemblies/waiting-test` — dados da máquina embutidos
- [ ] `POST /assemblies/{id}/advance` — avança etapa
- [ ] `POST /tests` — registra teste
- [ ] `GET /dashboard/summary` — contagens reais
- [ ] `GET /dashboard/assemblies-in-progress` — inclui empresa, cidade, estado
