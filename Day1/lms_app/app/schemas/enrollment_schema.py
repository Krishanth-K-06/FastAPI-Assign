from pydantic import BaseModel, Field


class EnrollmentBase(BaseModel):
    student_id: int = Field(..., gt=0)
    course_id: int = Field(..., gt=0)

class EnrollmentCreate(EnrollmentBase):
    pass

class EnrollmentResponse(EnrollmentBase):
    id: int

class StudentEnrollmentResponse(BaseModel):
    course_id: int
    course_title: str
