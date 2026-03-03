# Job schema
from pydantic import BaseModel
from typing import Optional

class JobCreate(BaseModel):
    title: str
    description: str
    salary: int
    company_id: int

class JobUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    salary: Optional[int] = None

class JobResponse(BaseModel):
    id: int
    title: str
    description: str
    salary: int
    company_id: int

    class Config:
        from_attributes = True