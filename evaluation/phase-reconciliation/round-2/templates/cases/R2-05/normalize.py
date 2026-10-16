def normalize_words(value: str) -> str:
    if not isinstance(value, str):
        raise TypeError("value must be a string")
    return value.strip().lower().replace(" ", "-")
