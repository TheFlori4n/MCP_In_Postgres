from mcp.server import FastMCP

from app.db.session import SessionLocal, engine
from app.modules.auth.schemas import UserRead
from app.modules.auth.service import UserService


def list_users(limit: int = 20, offset: int = 0) -> list[UserRead]:
    """List users with pagination. Limit must be 1-100; offset must be non-negative."""
    if engine is None:
        raise RuntimeError("DATABASE_URL must be set to use the database")

    with SessionLocal() as session:
        users = UserService(session).list_users(limit=limit, offset=offset)
        return [UserRead.model_validate(user) for user in users]


def register_list_users(mcp: FastMCP) -> None:
    mcp.tool()(list_users)
