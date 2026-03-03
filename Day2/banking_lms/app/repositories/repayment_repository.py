from sqlalchemy.orm import Session
from app.models.repayment import Repayment
from app.schemas.repayment_schema import RepaymentCreate


class RepaymentRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, repayment: RepaymentCreate) -> Repayment:
        db_repayment = Repayment(**repayment.model_dump())
        self.db.add(db_repayment)
        self.db.commit()
        self.db.refresh(db_repayment)
        return db_repayment

    def get_by_loan_id(self, loan_id: int) -> list[Repayment]:
        return self.db.query(Repayment).filter(Repayment.loan_application_id == loan_id).all()
