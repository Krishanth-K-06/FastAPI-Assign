from fastapi import APIRouter, Depends, status
from typing import List

from schemas.loan_schema import LoanCreate, LoanResponse
from services.loan_service import LoanService
from dependencies.loan_depencency import get_loan_service


router = APIRouter(prefix="/loans", tags=["Loans"])


@router.post(
    "",
    response_model=LoanResponse,
    status_code=status.HTTP_201_CREATED
)
def create_loan(
    loan: LoanCreate,
    service: LoanService = Depends(get_loan_service)
):
    return service.create_loan(loan)



@router.get(
    "",
    response_model=List[LoanResponse]
)
def get_all_loans(
    service: LoanService = Depends(get_loan_service)
):
    return service.get_all_loans()



@router.get(
    "/{loan_id}",
    response_model=LoanResponse
)
def get_loan(
    loan_id: int,
    service: LoanService = Depends(get_loan_service)
):
    return service.get_loan(loan_id)



@router.put(
    "/{loan_id}/approve"
)
def approve_loan(
    loan_id: int,
    service: LoanService = Depends(get_loan_service)
):
    updated = service.approve_loan(loan_id)
    return {
        "message": "Loan approved successfully",
        "status": updated["status"]
    }



@router.put(
    "/{loan_id}/reject"
)
def reject_loan(
    loan_id: int,
    service: LoanService = Depends(get_loan_service)
):
    updated = service.reject_loan(loan_id)
    return {
        "message": "Loan rejected successfully",
        "status": updated["status"]
    }