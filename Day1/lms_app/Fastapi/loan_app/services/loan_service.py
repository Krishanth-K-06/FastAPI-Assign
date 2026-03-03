from fastapi import HTTPException
from repositories.loan_repository import LoanRepository


class LoanService:
    def __init__(self, repository: LoanRepository):
        self.repository = repository

    # ------------------------
    # Create Loan
    # ------------------------
    def create_loan(self, loan_data):
        # Business rule: eligibility check
        if loan_data.loan_amount > loan_data.income * 10:
            raise HTTPException(
                status_code=400,
                detail="Loan amount exceeds eligibility limit"
            )

        loan_dict = loan_data.model_dump()
        loan_dict["status"] = "PENDING"

        return self.repository.create_loan(loan_dict)

    # ------------------------
    # Get Loan
    # ------------------------
    def get_loan(self, loan_id: int):
        loan = self.repository.get_loan_by_id(loan_id)
        if not loan:
            raise HTTPException(status_code=404, detail="Loan not found")
        return loan

    # ------------------------
    # Approve Loan
    # ------------------------
    def approve_loan(self, loan_id: int):
        loan = self.get_loan(loan_id)

        if loan["status"] != "PENDING":
            raise HTTPException(
                status_code=400,
                detail="Only pending loans can be approved"
            )

        loan["status"] = "APPROVED"
        return loan

    # ------------------------
    # Reject Loan
    # ------------------------
    def reject_loan(self, loan_id: int):
        loan = self.get_loan(loan_id)

        if loan["status"] != "PENDING":
            raise HTTPException(
                status_code=400,
                detail="Only pending loans can be rejected"
            )

        loan["status"] = "REJECTED"
        return loan

    # ------------------------
    # Get All Loans
    # ------------------------
    def get_all_loans(self):
        return self.repository.get_all_loans()