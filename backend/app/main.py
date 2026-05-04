from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.db.database import create_tables
from app.routers import machines, assemblies, tests, dashboard, steps

app = FastAPI(
    title="Controle de Montagem API",
    description="Backend para gestão de montagem e testes de máquinas.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Ajuste para o domínio do frontend em produção
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    create_tables()


app.include_router(machines.router)
app.include_router(assemblies.router)
app.include_router(tests.router)
app.include_router(dashboard.router)
app.include_router(steps.router)


@app.get("/", tags=["Health"])
def health():
    return {"status": "ok", "message": "Controle de Montagem API rodando."}
