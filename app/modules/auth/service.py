from sqlalchemy.orm import Session

from app.db.models import Role, User
from app.modules.auth.repository import RoleRepository, UserRepository
from app.modules.auth.schemas import RoleCreate, UserCreate


class RoleService:
    def __init__(self, session: Session) -> None:
        self.session = session
        self.repository = RoleRepository(session)

    def create_role(self, data: RoleCreate) -> Role:
        role = self.repository.create(data)
        self.session.commit()
        return role

    def get_role(self, role_id: int) -> Role | None:
        return self.repository.get(role_id)

    def list_roles(self) -> list[Role]:
        return self.repository.list()


class UserService:
    def __init__(self, session: Session) -> None:
        self.session = session
        self.repository = UserRepository(session)
        self.roles = RoleRepository(session)

    def create_user(self, data: UserCreate) -> User:
        if self.roles.get(data.role_id) is None:
            raise ValueError(f"Role {data.role_id} does not exist")

        user = self.repository.create(data)
        self.session.commit()
        return user

    def get_user(self, user_id: int) -> User | None:
        return self.repository.get(user_id)

    def list_users(self, limit: int = 20, offset: int = 0) -> list[User]:
        if not 1 <= limit <= 100:
            raise ValueError("limit must be between 1 and 100")
        if offset < 0:
            raise ValueError("offset must be non-negative")
        return self.repository.list(limit=limit, offset=offset)
