from pydantic import BaseModel


class LoanApplicationBase(BaseModel):
    user_id: int
    product_id: int
    requested_amount: float


class LoanApplicationCreate(LoanApplicationBase):
    pass


class LoanApplicationStatusUpdate(BaseModel):
    status: str
    approved_amount: float | None = None
    processed_by: int | None = None


class LoanApplicationResponse(LoanApplicationBase):
    id: int
    approved_amount: float | None
    status: str
    processed_by: int | None

    class Config:
        from_attributes = True
