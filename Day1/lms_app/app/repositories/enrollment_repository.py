from typing import Dict, List, Optional
from app.schemas.enrollment_schema import EnrollmentCreate, EnrollmentResponse


class EnrollmentRepository:

    def __init__(self):
        self.enrollments: Dict[int, EnrollmentResponse] = {}
        self._id_counter = 1

    def create(self, enrollment: EnrollmentCreate) -> EnrollmentResponse:
        new_enrollment = EnrollmentResponse(
            id=self._id_counter,
            student_id=enrollment.student_id,
            course_id=enrollment.course_id
        )
        self.enrollments[self._id_counter] = new_enrollment
        self._id_counter += 1
        return new_enrollment

    def get_all(self) -> List[EnrollmentResponse]:
        return list(self.enrollments.values())

    def get_by_id(self, enrollment_id: int) -> Optional[EnrollmentResponse]:
        return self.enrollments.get(enrollment_id)

    def get_by_student(self, student_id: int) -> List[EnrollmentResponse]:
        return [
            enrollment
            for enrollment in self.enrollments.values()
            if enrollment.student_id == student_id
        ]

    def exists(self, student_id: int, course_id: int) -> bool:
        return any(
            enrollment.student_id == student_id
            and enrollment.course_id == course_id
            for enrollment in self.enrollments.values()
        )