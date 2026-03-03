# Job service
from app.models.job import Job
from app.repositories.job_repository import JobRepository
from app.repositories.user_repository import UserRepository
from app.exceptions.custom_exceptions import (
    JobNotFoundException,
    UserNotFoundException,
    UnauthorizedActionException
)


class JobService:

    def __init__(self, job_repo: JobRepository, user_repo: UserRepository):
        self.job_repo = job_repo
        self.user_repo = user_repo

    # 🔹 Create Job
    def create_job(self, title: str, description: str, salary: int, company_id: int):

        # 1️⃣ Validate company exists
        company = self.user_repo.get_by_id(company_id)
        if not company:
            raise UserNotFoundException()

        # 2️⃣ Validate role (RBAC)
        if company.role not in ["admin", "recruiter"]:
            raise UnauthorizedActionException()

        job = Job(
            title=title,
            description=description,
            salary=salary,
            company_id=company_id
        )

        return self.job_repo.create(job)

    # 🔹 Get Single Job
    def get_job(self, job_id: int):
        job = self.job_repo.get_by_id(job_id)
        if not job:
            raise JobNotFoundException()
        return job

    # 🔹 List Jobs (Pagination)
    def list_jobs(self, skip: int = 0, limit: int = 10):
        return self.job_repo.get_all(skip=skip, limit=limit)

    # 🔹 Update Job
    def update_job(self, job_id: int, update_data: dict):

        job = self.job_repo.get_by_id(job_id)
        if not job:
            raise JobNotFoundException()

        for key, value in update_data.items():
            if value is not None:
                setattr(job, key, value)

        return self.job_repo.update(job)

    # 🔹 Delete Job
    def delete_job(self, job_id: int):

        job = self.job_repo.get_by_id(job_id)
        if not job:
            raise JobNotFoundException()

        self.job_repo.delete(job)