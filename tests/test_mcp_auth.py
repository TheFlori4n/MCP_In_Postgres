from starlette.testclient import TestClient

from app.core.config import get_settings
from app.mcp.asgi import app


def test_mcp_http_requires_api_key(monkeypatch) -> None:
    monkeypatch.setenv("MCP_API_KEY", "test-secret")
    get_settings.cache_clear()
    try:
        with TestClient(app) as client:
            assert client.get("/mcp").status_code == 401
            response = client.get(
                "/mcp", headers={"Authorization": "Bearer test-secret"}
            )
            assert response.status_code != 401
    finally:
        get_settings.cache_clear()
