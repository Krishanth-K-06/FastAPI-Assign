from sqlalchemy.orm import Session
from app.repositories.repayment_repository import RepaymentRepository
from app.schemas.repayment_schema import RepaymentCreate, RepaymentResponse


class RepaymentService:
    def __init__(self, db: Session):
        self.repository = RepaymentRepository(db)

    def create_repayment(self, repayment: RepaymentCreate) -> RepaymentResponse:
        db_repayment = self.repository.create(repayment)
        return RepaymentResponse.model_validate(db_repayment)

    def get_repayments_by_loan(self, loan_id: int) -> list[RepaymentResponse]:
        repayments = self.repository.get_by_loan_id(loan_id)
        return [RepaymentResponse.model_validate(repayment) for repayment in repayments]
