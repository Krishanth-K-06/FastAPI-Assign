from sqlalchemy.orm import Session
from app.models.loan_application import LoanApplication
from app.schemas.application_schema import LoanApplicationCreate, LoanApplicationStatusUpdate


class LoanApplicationRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, application: LoanApplicationCreate) -> LoanApplication:
        db_application = LoanApplication(**application.model_dump(), status="pending")
        self.db.add(db_application)
        self.db.commit()
        self.db.refresh(db_application)
        return db_application

    def get_by_id(self, application_id: int) -> LoanApplication | None:
        return self.db.query(LoanApplication).filter(LoanApplication.id == application_id).first()

    def get_all(self, skip: int = 0, limit: int = 10) -> list[LoanApplication]:
        return self.db.query(LoanApplication).offset(skip).limit(limit).all()

    def update_status(self, application_id: int, status_update: LoanApplicationStatusUpdate) -> LoanApplication | None:
        db_application = self.get_by_id(application_id)
        if not db_application:
            return None
        
        db_application.status = status_update.status
        if status_update.approved_amount is not None:
            db_application.approved_amount = status_update.approved_amount
        if status_update.processed_by is not None:
            db_application.processed_by = status_update.processed_by
        
        self.db.commit()
        self.db.refresh(db_application)
        return db_application
