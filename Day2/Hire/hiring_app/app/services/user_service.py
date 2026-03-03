from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.exceptions.custom_exceptions import (
    UserNotFoundException,
    DuplicateUserException
)


class UserService:

    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    # 🔹 Create User
    def create_user(self, name: str, email: str, role: str, password: str):

        # Check duplicate email
        existing_user = self.user_repo.get_by_email(email)
        if existing_user:
            raise DuplicateUserException()

        user = User(
            name=name,
            email=email,
            role=role,
            hashed_password=password  # storing as-is (homework simplicity)
        )

        return self.user_repo.create(user)

    # 🔹 Get User by ID
    def get_user(self, user_id: int):
        user = self.user_repo.get_by_id(user_id)
        if not user:
            raise UserNotFoundException()
        return user

    # 🔹 List Users (Pagination)
    def list_users(self, skip: int = 0, limit: int = 10):
        return self.user_repo.get_all(skip=skip, limit=limit)

    # 🔹 Delete User
    def delete_user(self, user_id: int):
        user = self.user_repo.get_by_id(user_id)
        if not user:
            raise UserNotFoundException()

        self.user_repo.delete(user)