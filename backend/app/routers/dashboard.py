from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.dashboard import DashboardSummary, StepErrorCount, AssemblyInProgress
from app.services import dashboard_service

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/summary", response_model=DashboardSummary)
def summary(db: Session = Depends(get_db)):
    return dashboard_service.get_summary(db)


@router.get("/errors-by-step", response_model=list[StepErrorCount])
def errors_by_step(db: Session = Depends(get_db)):
    return dashboard_service.get_errors_by_step(db)


@router.get("/tests-history", response_model=list[dict])
def tests_history(db: Session = Depends(get_db)):
    return dashboard_service.get_tests_history(db)


@router.get("/assemblies-in-progress", response_model=list[AssemblyInProgress])
def assemblies_in_progress(db: Session = Depends(get_db)):
    return dashboard_service.get_assemblies_in_progress(db)
