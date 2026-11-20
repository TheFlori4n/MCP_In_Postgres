```
./
├── app/
│   ├── main.py                  # FastAPI entry point
│   ├── mcp/
│   │   ├── tools/
│   │   ├── prompts/
│   │   └── resources/
│   ├── api/
|   │   ├── v1/
|   |   │   ├── endpoints/
|   |   │   │   └── messages/
│   │   │   └── routers.py
│   ├── core/
│   │   ├── config.py
│   │   ├── security.py
│   │   └── logging.py
│   └── db/
│       └── models.py
├── alembic/
├── tests/
├── .env.example
├── pyproject.toml
├── uv.lock
├── Dockerfile
└── docker-compose.yml
```

## Khởi chạy

```bash
uv sync
uv run uvicorn app.mcp.asgi:app --reload
```

Call mcp:

```bash
npx -y @modelcontextprotocol/inspector --cli http://127.0.0.1:8000/mcp --transport http --method tools/list --header "Authorization: MCP_API_KEY"
```

```bash
npx -y @modelcontextprotocol/inspector
```

## Database và Alembic

Schema mẫu có hai bảng: `roles` lưu vai trò; `users` lưu tài khoản và liên kết tới vai trò qua `role_id`.

Sao chép `.env.example` thành `.env` rồi cập nhật `DATABASE_URL` theo PostgreSQL của bạn. Nếu dùng Docker Compose, có thể khởi động PostgreSQL bằng `docker compose up -d db`; sau đó chạy migration:

```bash
uv run alembic upgrade head
```

Sau khi sửa model, tạo migration và xem lại file được sinh trước khi áp dụng:

```bash
uv run alembic revision --autogenerate -m "describe_change"
uv run alembic upgrade head
```

Trong môi trường phát triển có thể hoàn tác revision gần nhất bằng `uv run alembic downgrade -1`. Migration đầu tiên sẽ xóa bảng và dữ liệu nếu downgrade.

Chạy kiểm thử:

```bash
uv run pytest
```
