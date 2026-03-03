from typing import Dict, List, Optional
from app.schemas.course_schema import CourseCreate, CourseResponse


class CourseRepository:

    def __init__(self):
        self.courses: Dict[int, CourseResponse] = {}
        self._id_counter = 1

    def create(self, course: CourseCreate) -> CourseResponse:
        new_course = CourseResponse(
            id=self._id_counter,
            title=course.title,
            duration=course.duration
        )
        self.courses[self._id_counter] = new_course
        self._id_counter += 1
        return new_course

    def get_by_id(self, course_id: int) -> Optional[CourseResponse]:
        return self.courses.get(course_id)

    def get_all(self) -> List[CourseResponse]:
        return list(self.courses.values())