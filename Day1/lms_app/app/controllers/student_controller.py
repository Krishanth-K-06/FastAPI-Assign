from fastapi import APIRouter, Depends, HTTPException, status
from typing import List

from app.schemas.student_schema import StudentCreate, StudentResponse
from app.services.student_service import StudentService
from app.dependencies.dependencies import get_student_service


router = APIRouter()


@router.post("/students",response_model=StudentResponse,status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate,service: StudentService = Depends(get_student_service)):
    return service.create_student(student)


@router.get("/students/{student_id}",response_model=StudentResponse,status_code=status.HTTP_200_OK)
def get_student(student_id: int,service: StudentService = Depends(get_student_service)):
    try:
        return service.get_student(student_id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )


@router.get("/students",response_model=List[StudentResponse],status_code=status.HTTP_200_OK)
def get_all_students(service: StudentService = Depends(get_student_service)):
    return service.get_all_students()