# Job controller
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.schemas.job_schema import JobCreate, JobUpdate, JobResponse
from app.services.job_service import JobService
from app.repositories.job_repository import JobRepository
from app.repositories.user_repository import UserRepository
from app.core.database import get_db

router = APIRouter(prefix="/jobs", tags=["Jobs"])


def get_job_service(db: Session) -> JobService:
    job_repo = JobRepository(db)
    user_repo = UserRepository(db)
    return JobService(job_repo, user_repo)


# 🔹 Create Job
@router.post("", response_model=JobResponse, status_code=status.HTTP_201_CREATED)
def create_job(
    job_data: JobCreate,
    service: JobService = Depends(get_job_service)
):
    return service.create_job(
        title=job_data.title,
        description=job_data.description,
        salary=job_data.salary,
        company_id=job_data.company_id
    )


# 🔹 Get Job
@router.get("/{job_id}", response_model=JobResponse)
def get_job(
    job_id: int,
    service: JobService = Depends(get_job_service)
):
    return service.get_job(job_id)


# 🔹 List Jobs (Pagination)
@router.get("", response_model=list[JobResponse])
def list_jobs(
    skip: int = 0,
    limit: int = 10,
    service: JobService = Depends(get_job_service)
):
    return service.list_jobs(skip=skip, limit=limit)


# 🔹 Update Job
@router.put("/{job_id}", response_model=JobResponse)
def update_job(
    job_id: int,
    job_data: JobUpdate,
    service: JobService = Depends(get_job_service)
):
    return service.update_job(job_id, job_data.dict())


# 🔹 Delete Job
@router.delete("/{job_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_job(
    job_id: int,
    service: JobService = Depends(get_job_service)
):
    service.delete_job(job_id)