from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.db import models  # noqa: F401
from app.db.base import Base
from app.db.models import Role, User
from app.mcp.tools.users.list_users import list_users


def test_list_users_returns_paginated_users(monkeypatch) -> None:
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        role = Role(name="member")
        session.add(role)
        session.flush()
        session.add_all(
            [
                User(
                    username=f"user{index}",
                    email=f"user{index}@example.com",
                    role_id=role.id,
                )
                for index in range(3)
            ]
        )
        session.commit()

    monkeypatch.setattr("app.mcp.tools.users.list_users.engine", engine)
    monkeypatch.setattr(
        "app.mcp.tools.users.list_users.SessionLocal", lambda: Session(engine)
    )
    try:
        result = list_users(limit=2, offset=1)
        assert [user.username for user in result] == ["user1", "user2"]
        assert result[0].email == "user1@example.com"
    finally:
        engine.dispose()
