def redact_secret(value: str, visible_characters: int = 4) -> str:
    if len(value) <= visible_characters:
        return "*" * len(value)
    return f"{value[:visible_characters]}***"
    