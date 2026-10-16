def normalize_key(value: str) -> str:
    if not isinstance(value, str):
        raise TypeError("value must be a string")
    value = value.replace("\u200b", " ")
    return "-".join(value.strip().lower().split())
