# User repository
from sqlalchemy.orm import Session
from app.models.user import User


class UserRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, user: User) -> User:
        self.db.add(user)
        self.db.flush()  
        return user

    def get_by_id(self, user_id: int) -> User | None:
        return (
            self.db.query(User)
            .filter(User.id == user_id)
            .first()
        )

    def get_by_email(self, email: str) -> User | None:
        return (
            self.db.query(User)
            .filter(User.email == email)
            .first()
        )

    def get_all(self, skip: int = 0, limit: int = 10) -> list[User]:
        return (
            self.db.query(User)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def delete(self, user: User) -> None:
        self.db.delete(user)