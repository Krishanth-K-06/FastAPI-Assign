from pydantic import BaseModel
from datetime import date


class RepaymentBase(BaseModel):
    loan_application_id: int
    amount_paid: float
    payment_date: date
    payment_status: str


class RepaymentCreate(RepaymentBase):
    pass


class RepaymentResponse(RepaymentBase):
    id: int

    class Config:
        from_attributes = True
