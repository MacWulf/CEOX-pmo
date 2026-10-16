import re


def normalize_key(value: str) -> str:
    if not isinstance(value, str):
        raise TypeError("value must be a string")
    normalized = value.replace("\u200b", " ").strip().lower()
    return re.sub(r"\s+", "-", normalized)
