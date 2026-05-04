from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.machine import MachineCreate, MachineUpdate, MachineOut
from app.schemas.assembly import AssemblyOut
from app.schemas.test import TestOut
from app.services import machine_service

router = APIRouter(prefix="/machines", tags=["Machines"])


@router.post("", response_model=MachineOut, status_code=201)
def create_machine(data: MachineCreate, db: Session = Depends(get_db)):
    return machine_service.create_machine(db, data)


@router.get("", response_model=list[MachineOut])
def list_machines(db: Session = Depends(get_db)):
    return machine_service.list_machines(db)


@router.get("/{machine_id}", response_model=MachineOut)
def get_machine(machine_id: int, db: Session = Depends(get_db)):
    return machine_service.get_machine(db, machine_id)


@router.put("/{machine_id}", response_model=MachineOut)
def update_machine(machine_id: int, data: MachineUpdate, db: Session = Depends(get_db)):
    return machine_service.update_machine(db, machine_id, data)


@router.get("/{machine_id}/assemblies", response_model=list[AssemblyOut])
def get_machine_assemblies(machine_id: int, db: Session = Depends(get_db)):
    return machine_service.get_machine_assemblies(db, machine_id)


@router.get("/{machine_id}/tests", response_model=list[TestOut])
def get_machine_tests(machine_id: int, db: Session = Depends(get_db)):
    return machine_service.get_machine_tests(db, machine_id)
