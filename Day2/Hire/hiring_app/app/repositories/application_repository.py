# Application repository
from sqlalchemy.orm import Session
from app.models.application import Application


class ApplicationRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, application: Application) -> Application:
        self.db.add(application)
        self.db.commit()
        self.db.refresh(application)
        return application

    def get_by_id(self, application_id: int) -> Application | None:
        return (
            self.db.query(Application)
            .filter(Application.id == application_id)
            .first()
        )

    def get_by_user_id(self, user_id: int) -> list[Application]:
        return (
            self.db.query(Application)
            .filter(Application.user_id == user_id)
            .all()
        )

    def get_by_job_id(self, job_id: int) -> list[Application]:
        return (
            self.db.query(Application)
            .filter(Application.job_id == job_id)
            .all()
        )

    def update_status(self, application: Application, new_status: str) -> Application:
        application.status = new_status
        self.db.commit()
        self.db.refresh(application)
        return application

    def delete(self, application: Application) -> None:
        self.db.delete(application)
        self.db.commit()