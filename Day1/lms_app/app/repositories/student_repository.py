from typing import Dict, List, Optional
from app.schemas.student_schema import StudentCreate, StudentResponse


class StudentRepository:

    def __init__(self):
        self.students: Dict[int, StudentResponse] = {}
        self._id_counter = 1

    def create(self, student: StudentCreate) -> StudentResponse:
        new_student = StudentResponse(
            id=self._id_counter,
            name=student.name,
            email=student.email
        )
        self.students[self._id_counter] = new_student
        self._id_counter += 1
        return new_student

    def get_by_id(self, student_id: int) -> Optional[StudentResponse]:
        return self.students.get(student_id)

    def get_all(self) -> List[StudentResponse]:
        return list(self.students.values())