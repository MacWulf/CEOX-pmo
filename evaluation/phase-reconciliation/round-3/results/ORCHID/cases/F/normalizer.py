def normalize_state(value: str) -> str:
    normalized = " ".join(value.split()).lower()
    if normalized == "to-do":
        return "todo"
    return normalized.replace(" ", "_")
