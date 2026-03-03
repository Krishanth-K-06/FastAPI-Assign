# Application service
from app.models.application import Application
from app.repositories.application_repository import ApplicationRepository
from app.repositories.user_repository import UserRepository
from app.repositories.job_repository import JobRepository
from app.exceptions.custom_exceptions import (
    UserNotFoundException,
    JobNotFoundException,
    DuplicateApplicationException
)


class ApplicationService:

    def __init__(
        self,
        application_repo: ApplicationRepository,
        user_repo: UserRepository,
        job_repo: JobRepository
    ):
        self.application_repo = application_repo
        self.user_repo = user_repo
        self.job_repo = job_repo

    def apply_for_job(self, user_id: int, job_id: int):
        user = self.user_repo.get_by_id(user_id)
        if not user:
            raise UserNotFoundException()

        # 2️⃣ Validate job exists
        job = self.job_repo.get_by_id(job_id)
        if not job:
            raise JobNotFoundException()

        # 3️⃣ Prevent duplicate application
        existing_apps = self.application_repo.get_by_user_id(user_id)
        for app in existing_apps:
            if app.job_id == job_id:
                raise DuplicateApplicationException()

        # 4️⃣ Create application
        application = Application(
            user_id=user_id,
            job_id=job_id,
            status="applied"
        )

        return self.application_repo.create(application)