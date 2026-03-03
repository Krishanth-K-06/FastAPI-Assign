from app.repositories.enrollment_repository import EnrollmentRepository
from app.repositories.student_repository import StudentRepository
from app.repositories.course_repository import CourseRepository
from app.schemas.enrollment_schema import (EnrollmentCreate,EnrollmentResponse,StudentEnrollmentResponse,)


class EnrollmentService:

    def __init__(self,enrollment_repo: EnrollmentRepository,student_repo: StudentRepository,course_repo: CourseRepository):
        self.enrollment_repo = enrollment_repo
        self.student_repo = student_repo
        self.course_repo = course_repo

    def enroll_student(self, enrollment: EnrollmentCreate) -> EnrollmentResponse:
        student = self.student_repo.get_by_id(enrollment.student_id)
        if not student:
            raise ValueError("Student not found")

        course = self.course_repo.get_by_id(enrollment.course_id)
        if not course:
            raise ValueError("Course not found")

        if self.enrollment_repo.exists(enrollment.student_id, enrollment.course_id):
            raise ValueError("Already enrolled")

        return self.enrollment_repo.create(enrollment)

    def get_all_enrollments(self):
        return self.enrollment_repo.get_all()

    def get_enrollments_by_student(self, student_id: int):

        student = self.student_repo.get_by_id(student_id)
        if not student:
            raise ValueError("Student not found")

        enrollments = self.enrollment_repo.get_by_student(student_id)

        result = []
        for enrollment in enrollments:
            course = self.course_repo.get_by_id(enrollment.course_id)
            result.append(
                StudentEnrollmentResponse(
                    course_id=course.id,
                    course_title=course.title
                )
            )
        return result