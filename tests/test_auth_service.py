import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.db import models  # noqa: F401
from app.db.base import Base
from app.modules.auth.schemas import RoleCreate, UserCreate
from app.modules.auth.service import RoleService, UserService


@pytest.fixture
def db_session():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        yield session
    engine.dispose()


def test_create_role_and_user(db_session: Session) -> None:
    role = RoleService(db_session).create_role(RoleCreate(name="member"))
    user = UserService(db_session).create_user(
        UserCreate(username="sample", email="sample@example.com", role_id=role.id)
    )

    assert user.id is not None
    assert user.role_id == role.id
    assert user.is_active is True
    assert UserService(db_session).get_user(user.id).email == "sample@example.com"


def test_create_user_requires_existing_role(db_session: Session) -> None:
    with pytest.raises(ValueError, match="Role 99 does not exist"):
        UserService(db_session).create_user(
            UserCreate(username="sample", email="sample@example.com", role_id=99)
        )
