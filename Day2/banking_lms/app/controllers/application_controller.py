from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services.application_service import LoanApplicationService
from app.schemas.application_schema import LoanApplicationCreate, LoanApplicationStatusUpdate, LoanApplicationResponse

router = APIRouter(prefix="/loan-applications", tags=["loan-applications"])


@router.post("", response_model=LoanApplicationResponse, status_code=status.HTTP_201_CREATED)
def create_application(application: LoanApplicationCreate, db: Session = Depends(get_db)):
    service = LoanApplicationService(db)
    return service.create_application(application)


@router.get("/{application_id}", response_model=LoanApplicationResponse)
def get_application(application_id: int, db: Session = Depends(get_db)):
    service = LoanApplicationService(db)
    application = service.get_application(application_id)
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    return application


@router.get("", response_model=list[LoanApplicationResponse])
def list_applications(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    service = LoanApplicationService(db)
    return service.list_applications(skip, limit)


@router.put("/{application_id}/status", response_model=LoanApplicationResponse)
def update_application_status(application_id: int, status_update: LoanApplicationStatusUpdate, db: Session = Depends(get_db)):
    service = LoanApplicationService(db)
    application = service.update_application_status(application_id, status_update)
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    return application
