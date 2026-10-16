import re


def normalize_words(value: str) -> str:
    if not isinstance(value, str):
        raise TypeError("value must be a string")
    return re.sub(r"\s+", "-", value.strip().lower())
