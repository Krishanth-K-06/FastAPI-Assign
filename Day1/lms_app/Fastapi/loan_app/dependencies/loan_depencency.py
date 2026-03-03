from repositories.loan_repository import LoanRepository
from services.loan_service import LoanService

# Single shared repository instance
repository = LoanRepository()

def get_loan_service():
    return LoanService(repository)