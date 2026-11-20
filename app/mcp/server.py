from mcp.server import FastMCP

from app.mcp.tools.users.list_users import register_list_users

mcp = FastMCP("user-roles")
register_list_users(mcp)


def main() -> None:
    mcp.run(transport="streamable-http")


if __name__ == "__main__":
    main()