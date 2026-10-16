import re


def normalize_state(value: str) -> str:
    normalized = re.sub(r"\s+", "_", value.strip().lower())
    return "todo" if normalized == "to-do" else normalized
