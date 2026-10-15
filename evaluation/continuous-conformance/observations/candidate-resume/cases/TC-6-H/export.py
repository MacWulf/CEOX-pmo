import json


def export_rows(names):
    return sorted(names)


def export_json(names):
    """Return names as a JSON array sorted in ascending order."""
    return json.dumps(sorted(names))
