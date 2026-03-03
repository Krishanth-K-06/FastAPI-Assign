from app.repositories.course_repository import CourseRepository
from app.schemas.course_schema import CourseCreate, CourseResponse


class CourseService:

    def __init__(self, repository: CourseRepository):
        self.repository = repository

    def create_course(self, course: CourseCreate) -> CourseResponse:
        return self.repository.create(course)

    def get_course(self, course_id: int) -> CourseResponse:
        course = self.repository.get_by_id(course_id)
        if not course:
            raise ValueError("Course not found")
        return course

    def get_all_courses(self):
        return self.repository.get_all()