from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.test import TestCreate, TestOut
from app.services import test_service

router = APIRouter(prefix="/tests", tags=["Tests"])


@router.post("", response_model=TestOut, status_code=201)
def create_test(data: TestCreate, db: Session = Depends(get_db)):
    return test_service.create_test(db, data)


@router.get("", response_model=list[TestOut])
def list_tests(db: Session = Depends(get_db)):
    return test_service.list_tests(db)


@router.get("/{test_id}", response_model=TestOut)
def get_test(test_id: int, db: Session = Depends(get_db)):
    return test_service.get_test(db, test_id)
