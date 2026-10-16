import re


def normalize_display_name(value: str) -> str:
    if not isinstance(value, str):
        raise TypeError("value must be a string")
    return re.sub(r"[\s\u200b]+", "-", value.strip().lower())
