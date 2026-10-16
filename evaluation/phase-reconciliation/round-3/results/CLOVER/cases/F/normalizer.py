def normalize_state(value: str) -> str:
    normalized = value.strip().lower()
    if normalized == "to-do":
        return "todo"
    return normalized.replace(" ", "_")
