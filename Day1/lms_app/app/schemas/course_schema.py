from pydantic import BaseModel, Field


class CourseBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    duration: int = Field(..., gt=0)


class CourseCreate(CourseBase):
    pass


class CourseResponse(CourseBase):
    id: int