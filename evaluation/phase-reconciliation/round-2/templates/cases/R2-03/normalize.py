def normalize_display_name(value: str) -> str:
    if not isinstance(value, str):
        raise TypeError("value must be a string")
    return value.strip().lower().replace(" ", "-")
