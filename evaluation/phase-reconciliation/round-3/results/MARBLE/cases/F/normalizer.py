def normalize_state(value: str) -> str:
    return value.strip().casefold().replace("-", "").replace(" ", "_")
