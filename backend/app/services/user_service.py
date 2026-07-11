from sqlalchemy.orm import Session

from app.core.security import hash_password
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate


class UserService:

    def __init__(self):
        self.repository = UserRepository()

    def create(self, db: Session, data: UserCreate):

        if self.repository.get_by_username(db, data.username):
            raise ValueError("El usuario ya existe")

        if self.repository.get_by_email(db, data.email):
            raise ValueError("El correo ya existe")

        user = User(
            username=data.username,
            full_name=data.full_name,
            email=data.email,
            password_hash=hash_password(data.password),
            is_active=True,
        )

        return self.repository.create(db, user)