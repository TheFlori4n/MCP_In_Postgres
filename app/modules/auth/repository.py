from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import Role, User
from app.modules.auth.schemas import RoleCreate, UserCreate


class RoleRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def create(self, data: RoleCreate) -> Role:
        role = Role(name=data.name)
        self.session.add(role)
        self.session.flush()
        return role

    def get(self, role_id: int) -> Role | None:
        return self.session.get(Role, role_id)

    def list(self) -> list[Role]:
        return list(self.session.scalars(select(Role).order_by(Role.id)))


class UserRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def create(self, data: UserCreate) -> User:
        user = User(**data.model_dump())
        self.session.add(user)
        self.session.flush()
        return user

    def get(self, user_id: int) -> User | None:
        return self.session.get(User, user_id)

    def list(self, limit: int = 20, offset: int = 0) -> list[User]:
        statement = select(User).order_by(User.id).limit(limit).offset(offset)
        return list(self.session.scalars(statement))
