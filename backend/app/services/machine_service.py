from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.db.models import Machine, Assembly, Test
from app.schemas.machine import MachineCreate, MachineUpdate


def create_machine(db: Session, data: MachineCreate) -> Machine:
    machine = Machine(**data.model_dump())
    db.add(machine)
    db.commit()
    db.refresh(machine)
    return machine


def list_machines(db: Session) -> list[Machine]:
    return db.query(Machine).order_by(Machine.id.desc()).all()


def get_machine(db: Session, machine_id: int) -> Machine:
    machine = db.query(Machine).filter(Machine.id == machine_id).first()
    if not machine:
        raise HTTPException(status_code=404, detail=f"Máquina {machine_id} não encontrada.")
    return machine


def update_machine(db: Session, machine_id: int, data: MachineUpdate) -> Machine:
    machine = get_machine(db, machine_id)
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(machine, field, value)
    db.commit()
    db.refresh(machine)
    return machine


def get_machine_assemblies(db: Session, machine_id: int) -> list[Assembly]:
    get_machine(db, machine_id)  # verifica existência
    return (
        db.query(Assembly)
        .filter(Assembly.machine_id == machine_id)
        .order_by(Assembly.id.desc())
        .all()
    )


def get_machine_tests(db: Session, machine_id: int) -> list[Test]:
    get_machine(db, machine_id)  # verifica existência
    assemblies = db.query(Assembly).filter(Assembly.machine_id == machine_id).all()
    assembly_ids = [a.id for a in assemblies]
    if not assembly_ids:
        return []
    return (
        db.query(Test)
        .filter(Test.assembly_id.in_(assembly_ids))
        .order_by(Test.id.desc())
        .all()
    )
