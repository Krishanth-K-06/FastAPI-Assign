# Application controller
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.schemas.application_schema import (
    ApplicationCreate,
    ApplicationResponse
)
from app.services.application_service import ApplicationService
from app.repositories.application_repository import ApplicationRepository
from app.repositories.user_repository import UserRepository
from app.repositories.job_repository import JobRepository
from app.core.database import get_db

router = APIRouter(prefix="/applications", tags=["Applications"])


def get_application_service(db: Session) -> ApplicationService:
    app_repo = ApplicationRepository(db)
    user_repo = UserRepository(db)
    job_repo = JobRepository(db)
    return ApplicationService(app_repo, user_repo, job_repo)


# 🔹 Apply for Job
@router.post("", response_model=ApplicationResponse, status_code=status.HTTP_201_CREATED)
def apply_for_job(
    app_data: ApplicationCreate,
    service: ApplicationService = Depends(get_application_service)
):
    return service.apply_for_job(
        user_id=app_data.user_id,
        job_id=app_data.job_id
    )


# 🔹 Get Application
@router.get("/{application_id}", response_model=ApplicationResponse)
def get_application(
    application_id: int,
    service: ApplicationService = Depends(get_application_service)
):
    return service.application_repo.get_by_id(application_id)


# 🔹 Get Applications by User
@router.get("/user/{user_id}", response_model=list[ApplicationResponse])
def get_user_applications(
    user_id: int,
    service: ApplicationService = Depends(get_application_service)
):
    return service.application_repo.get_by_user_id(user_id)