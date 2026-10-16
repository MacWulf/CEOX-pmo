import re
import unicodedata


def normalize_label(value: str) -> str:
    if not isinstance(value, str):
        raise TypeError("value must be a string")
    value = unicodedata.normalize("NFKC", value).strip().lower()
    value = re.sub(r"[^\w\s-]", "", value, flags=re.UNICODE)
    value = re.sub(r"\s+", "-", value)
    return re.sub(r"-+", "-", value)
