from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas.enrollment_schema import (EnrollmentCreate,EnrollmentResponse,StudentEnrollmentResponse)
from app.services.enrollment_service import EnrollmentService
from app.dependencies.dependencies import get_enrollment_service

router = APIRouter()


@router.post("/enrollments",response_model=EnrollmentResponse,status_code=status.HTTP_201_CREATED)
def enroll_student(enrollment: EnrollmentCreate,service: EnrollmentService = Depends(get_enrollment_service)):
    try:
        return service.enroll_student(enrollment)
    except ValueError as e:
        message = str(e)

        if message == "Already enrolled":
            raise HTTPException(status_code=400, detail=message)
        elif message in ["Student not found", "Course not found"]:
            raise HTTPException(status_code=404, detail=message)
        else:
            raise HTTPException(status_code=400, detail=message)


@router.get("/enrollments",response_model=list[EnrollmentResponse])
def get_all_enrollments(service: EnrollmentService = Depends(get_enrollment_service)):
    return service.get_all_enrollments()


@router.get("/enrollments/students/{student_id}",response_model=list[StudentEnrollmentResponse])
def get_enrollments_by_student(student_id: int,service: EnrollmentService = Depends(get_enrollment_service)):
    try:
        return service.get_enrollments_by_student(student_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))