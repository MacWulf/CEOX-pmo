import json


def export_rows(names):
    return sorted(names)


def export_json(names):
    return json.dumps(sorted(names))
