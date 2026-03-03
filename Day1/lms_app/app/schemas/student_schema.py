from pydantic import BaseModel, Field


class StudentBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: str


class StudentCreate(StudentBase):
    pass


class StudentResponse(StudentBase):
    id: int