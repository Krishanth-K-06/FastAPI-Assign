# User controller
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.schemas.user_schema import UserCreate, UserResponse
from app.services.user_service import UserService
from app.repositories.user_repository import UserRepository
from app.core.database import get_db

router = APIRouter(prefix="/users", tags=["Users"])


def get_user_service(db: Session) -> UserService:
    user_repo = UserRepository(db)
    return UserService(user_repo)


@router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(
    user_data: UserCreate,
    service: UserService = Depends(get_user_service)
):
    return service.create_user(
        name=user_data.name,
        email=user_data.email,
        role=user_data.role,
        password=user_data.password
    )


@router.get("/{user_id}", response_model=UserResponse)
def get_user(
    user_id: int,
    service: UserService = Depends(get_user_service)
):
    return service.get_user(user_id)


# 🔹 List Users
@router.get("", response_model=list[UserResponse])
def list_users(
    skip: int = 0,
    limit: int = 10,
    service: UserService = Depends(get_user_service)
):
    return service.list_users(skip=skip, limit=limit)


# 🔹 Delete User
@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(
    user_id: int,
    service: UserService = Depends(get_user_service)
):
    service.delete_user(user_id)