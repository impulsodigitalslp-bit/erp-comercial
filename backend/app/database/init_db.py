from app.database.base import Base
from app.database.session import engine

from app.models.user import User
from app.database.seed import create_admin


def init_db():
    Base.metadata.create_all(bind=engine)
    create_admin()