from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.assembly import AssemblyStart, AssemblyAdvance, AssemblyOut, AssemblyRich
from app.services import assembly_service

router = APIRouter(prefix="/assemblies", tags=["Assemblies"])


@router.post("/start", response_model=AssemblyOut, status_code=201)
def start_assembly(data: AssemblyStart, db: Session = Depends(get_db)):
    return assembly_service.start_assembly(db, data)


@router.get("/in-progress", response_model=list[AssemblyRich])
def list_in_progress(db: Session = Depends(get_db)):
    return assembly_service.list_in_progress(db)


@router.get("/waiting-test", response_model=list[AssemblyRich])
def list_waiting_test(db: Session = Depends(get_db)):
    return assembly_service.list_waiting_test(db)


@router.get("/{assembly_id}", response_model=AssemblyOut)
def get_assembly(assembly_id: int, db: Session = Depends(get_db)):
    return assembly_service.get_assembly(db, assembly_id)


@router.post("/{assembly_id}/advance", response_model=AssemblyOut)
def advance_step(assembly_id: int, data: AssemblyAdvance, db: Session = Depends(get_db)):
    return assembly_service.advance_step(db, assembly_id, data)
