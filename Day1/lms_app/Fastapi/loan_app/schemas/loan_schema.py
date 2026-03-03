from pydantic import BaseModel, Field
from enum import Enum


class LoanStatus(str, Enum):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"


class LoanCreate(BaseModel):
    applicant_name: str = Field(..., min_length=2, max_length=100)
    income: float = Field(..., gt=0)
    loan_amount: float = Field(..., gt=0)


class LoanResponse(BaseModel):
    id: int
    applicant_name: str
    income: float
    loan_amount: float
    status: LoanStatus

