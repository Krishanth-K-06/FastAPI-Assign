from app.repositories.student_repository import StudentRepository
from app.schemas.student_schema import StudentCreate, StudentResponse


class StudentService:

    def __init__(self, repository: StudentRepository):
        self.repository = repository

    def create_student(self, student: StudentCreate) -> StudentResponse:
        return self.repository.create(student)

    def get_student(self, student_id: int) -> StudentResponse:
        student = self.repository.get_by_id(student_id)
        if not student:
            raise ValueError("Student not found")
        return student

    def get_all_students(self):
        return self.repository.get_all()