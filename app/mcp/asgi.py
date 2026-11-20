import secrets
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from starlette.applications import Starlette
from starlette.middleware import Middleware
from starlette.requests import Request
from starlette.responses import JSONResponse
from starlette.routing import Mount

from app.core.config import get_settings
from app.mcp.server import mcp


class ApiKeyMiddleware:
    def __init__(self, app) -> None:
        self.app = app

    async def __call__(self, scope, receive, send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        request = Request(scope)
        settings = get_settings()
        # print(request.headers)
        expected_key = settings.mcp_api_key
        authorization = request.headers.get("authorization", "")
        scheme, _, supplied_key = authorization.partition(" ")

        if (
            expected_key is None
            or scheme.lower() != "bearer"
            or not secrets.compare_digest(supplied_key, expected_key.get_secret_value())
        ):
            response = JSONResponse({"detail": "Unauthorized"}, status_code=401)
            await response(scope, receive, send)
            return

        await self.app(scope, receive, send)


@asynccontextmanager
async def lifespan(_: Starlette) -> AsyncGenerator[None, None]:
    async with mcp.session_manager.run():
        yield


app = Starlette(
    routes=[Mount("/", app=mcp.streamable_http_app())],
    middleware=[Middleware(ApiKeyMiddleware)],
    lifespan=lifespan,
)
