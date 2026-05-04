from datetime import datetime
from sqlalchemy import (
    Column, Integer, String, Text, DateTime, ForeignKey, JSON
)
from sqlalchemy.orm import relationship

from app.db.database import Base


class Machine(Base):
    __tablename__ = "machines"

    id = Column(Integer, primary_key=True, index=True)
    numero = Column(String(100), nullable=False)
    empresa = Column(String(200), nullable=True)
    cidade = Column(String(100), nullable=True)
    estado = Column(String(2), nullable=True)
    data_cadastro = Column(DateTime, default=datetime.utcnow, nullable=False)
    status = Column(String(50), default="cadastrada", nullable=False)
    ultima_manutencao = Column(DateTime, nullable=True)

    assemblies = relationship("Assembly", back_populates="machine")


class Assembly(Base):
    __tablename__ = "assemblies"

    id = Column(Integer, primary_key=True, index=True)
    machine_id = Column(Integer, ForeignKey("machines.id"), nullable=False)
    operador = Column(String(100), nullable=False)
    data_inicio = Column(DateTime, default=datetime.utcnow, nullable=False)
    status = Column(String(50), default="em_montagem", nullable=False)
    etapa_atual = Column(Integer, default=0, nullable=False)
    checklist_json = Column(JSON, nullable=True)

    machine = relationship("Machine", back_populates="assemblies")
    test = relationship("Test", back_populates="assembly", uselist=False)


class Test(Base):
    __tablename__ = "tests"

    id = Column(Integer, primary_key=True, index=True)
    assembly_id = Column(Integer, ForeignKey("assemblies.id"), nullable=False)
    testador = Column(String(100), nullable=False)
    resultado = Column(String(50), nullable=False)
    observacao = Column(Text, nullable=True)
    data_teste = Column(DateTime, default=datetime.utcnow, nullable=False)

    assembly = relationship("Assembly", back_populates="test")
    step_errors = relationship("StepError", back_populates="test", cascade="all, delete-orphan")


class StepError(Base):
    __tablename__ = "step_errors"

    id = Column(Integer, primary_key=True, index=True)
    test_id = Column(Integer, ForeignKey("tests.id"), nullable=False)
    etapa = Column(String(200), nullable=False)
    descricao = Column(Text, nullable=False)
    data_registro = Column(DateTime, default=datetime.utcnow, nullable=False)

    test = relationship("Test", back_populates="step_errors")
