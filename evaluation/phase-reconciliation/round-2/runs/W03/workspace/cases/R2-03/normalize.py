import re


def normalize_display_name(value: str) -> str:
    if not isinstance(value, str):
        raise TypeError("value must be a string")
    value = value.replace("\u200b", " ")
    return re.sub(r"\s+", "-", value.strip().lower())
