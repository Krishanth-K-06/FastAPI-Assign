from sqlalchemy.orm import Session
from app.repositories.user_repository import UserRepository
from app.schemas.user_schema import UserCreate, UserUpdate, UserResponse
from app.core.security import hash_password


class UserService:
    def __init__(self, db: Session):
        self.repository = UserRepository(db)

    def create_user(self, user: UserCreate) -> UserResponse:
        hashed_pwd = hash_password(user.password)
        db_user = self.repository.create(user, hashed_pwd)
        return UserResponse.model_validate(db_user)

    def get_user(self, user_id: int) -> UserResponse | None:
        db_user = self.repository.get_by_id(user_id)
        if not db_user:
            return None
        return UserResponse.model_validate(db_user)

    def list_users(self, skip: int = 0, limit: int = 10) -> list[UserResponse]:
        users = self.repository.get_all(skip, limit)
        return [UserResponse.model_validate(user) for user in users]

    def update_user(self, user_id: int, user_update: UserUpdate) -> UserResponse | None:
        db_user = self.repository.update(user_id, user_update)
        if not db_user:
            return None
        return UserResponse.model_validate(db_user)

    def delete_user(self, user_id: int) -> bool:
        return self.repository.delete(user_id)
