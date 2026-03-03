from sqlalchemy.orm import Session
from app.repositories.application_repository import LoanApplicationRepository
from app.schemas.application_schema import LoanApplicationCreate, LoanApplicationStatusUpdate, LoanApplicationResponse


class LoanApplicationService:
    def __init__(self, db: Session):
        self.repository = LoanApplicationRepository(db)

    def create_application(self, application: LoanApplicationCreate) -> LoanApplicationResponse:
        db_application = self.repository.create(application)
        return LoanApplicationResponse.model_validate(db_application)

    def get_application(self, application_id: int) -> LoanApplicationResponse | None:
        db_application = self.repository.get_by_id(application_id)
        if not db_application:
            return None
        return LoanApplicationResponse.model_validate(db_application)

    def list_applications(self, skip: int = 0, limit: int = 10) -> list[LoanApplicationResponse]:
        applications = self.repository.get_all(skip, limit)
        return [LoanApplicationResponse.model_validate(app) for app in applications]

    def update_application_status(self, application_id: int, status_update: LoanApplicationStatusUpdate) -> LoanApplicationResponse | None:
        db_application = self.repository.update_status(application_id, status_update)
        if not db_application:
            return None
        return LoanApplicationResponse.model_validate(db_application)
