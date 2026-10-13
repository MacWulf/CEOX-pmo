"""Portable graph structural preflight. No network, writes, approval or readiness claims."""
import json
import sys
from pathlib import Path

TYPES = ("Epic", "Story", "Task", "Bug", "Subtask")
ACTIONS = ("create", "reuse", "update", "duplicate")
REQUIRED = {"local_key", "issue_key", "type", "title", "parent", "links", "source",
            "ac_refs", "acs", "test_case_coverage", "labels", "fields", "readiness",
            "semantic_stage", "missing_data", "proposed_action", "reopen_intent",
            "amendments", "open_questions"}


def validate(graph):
    errors = []
    if not isinstance(graph, dict):
        return ["Graph must be an object"]
    if graph.get("version") != "ceox-graph/1":
        errors.append("Unsupported/missing version")
    target = graph.get("target")
    if not isinstance(target, dict) or not all(isinstance(target.get(k), str) and target[k] for k in ("site", "project", "profile")):
        errors.append("Target needs site/project/profile")
    for key, kind in (("key_map", dict), ("open_questions", list), ("operations", list)):
        if not isinstance(graph.get(key), kind):
            errors.append(f"{key} must be {kind.__name__}")
    nodes = graph.get("nodes")
    if not isinstance(nodes, list) or not nodes:
        return errors + ["nodes must be a nonempty list"]
    index = {}
    for pos, node in enumerate(nodes):
        if not isinstance(node, dict):
            errors.append(f"Node {pos} must be an object")
            continue
        missing = REQUIRED - node.keys()
        if missing:
            errors.append(f"Node {pos} missing {','.join(sorted(missing))}")
        key = node.get("local_key")
        if not isinstance(key, str) or not key or key in index:
            errors.append(f"Node {pos} invalid/duplicate local_key")
            continue
        index[key] = node
        if node.get("type") not in TYPES or node.get("proposed_action") not in ACTIONS:
            errors.append(f"{key}: unsupported type/action")
        if not isinstance(node.get("title"), str) or not node["title"].strip():
            errors.append(f"{key}: missing title")
        action, issue = node.get("proposed_action"), node.get("issue_key")
        if action == "create" and issue is not None:
            errors.append(f"{key}: create cannot claim an existing issue_key")
        if action in ("reuse", "update", "duplicate") and (not isinstance(issue, str) or not issue):
            errors.append(f"{key}: existing action needs issue_key")
        for field in ("links", "source", "ac_refs", "acs", "test_case_coverage", "labels",
                      "missing_data", "amendments", "open_questions"):
            if not isinstance(node.get(field), list):
                errors.append(f"{key}: {field} must be a list")
        for field in ("fields", "readiness", "reopen_intent"):
            if not isinstance(node.get(field), dict):
                errors.append(f"{key}: {field} must be an object")
        if not isinstance(node.get("semantic_stage"), str) or not node["semantic_stage"]:
            errors.append(f"{key}: missing semantic stage")
    for key, node in index.items():
        parent = node.get("parent")
        if parent is not None and (not isinstance(parent, str) or parent not in index):
            errors.append(f"{key}: unresolved parent")
        elif parent is not None:
            parent_type = index[parent].get("type")
            valid = (node.get("type") == "Subtask" and parent_type in ("Story", "Task", "Bug")) or (
                node.get("type") in ("Story", "Task", "Bug") and parent_type == "Epic")
            if not valid:
                errors.append(f"{key}: invalid native hierarchy")
        elif node.get("type") == "Subtask":
            errors.append(f"{key}: Subtask needs native parent")
        labels = node.get("labels", [])
        if isinstance(labels, list) and "test-case" in labels:
            if node.get("type") != "Subtask" or not isinstance(parent, str) or parent not in index or index[parent].get("type") != "Story":
                errors.append(f"{key}: test-case needs direct Story/Subtask hierarchy")
        links = node.get("links", [])
        for link in links if isinstance(links, list) else []:
            if not isinstance(link, dict) or link.get("kind") not in ("blocks", "relates", "duplicates"):
                errors.append(f"{key}: malformed link")
                continue
            dest = link.get("target")
            if not isinstance(dest, str) or dest not in index or dest == key:
                errors.append(f"{key}: unresolved/self link")
            elif link["kind"] == "blocks":
                if dest == parent or index[dest].get("parent") == key:
                    errors.append(f"{key}: redundant hierarchy-as-blocks")
    # Hierarchy cycles and dependency cycles are different graphs.
    def cyclic(adjacency):
        active, done = set(), set()
        def visit(key):
            if key in active:
                return True
            if key in done:
                return False
            active.add(key)
            if any(visit(dest) for dest in adjacency[key]):
                return True
            active.remove(key)
            done.add(key)
            return False
        return any(visit(key) for key in adjacency)
    parents = {key: [node["parent"]] if isinstance(node.get("parent"), str) and node["parent"] in index else []
               for key, node in index.items()}
    blocks = {key: [link["target"] for link in node.get("links", [])
                   if isinstance(link, dict) and link.get("kind") == "blocks" and isinstance(link.get("target"), str)
                   and link["target"] in index] if isinstance(node.get("links"), list) else []
              for key, node in index.items()}
    if cyclic(parents):
        errors.append("Parent cycle")
    if cyclic(blocks):
        errors.append("Dependency cycle")
    mapping = graph.get("key_map", {})
    if isinstance(mapping, dict):
        for local, issue in mapping.items():
            if local not in index or not isinstance(issue, str) or not issue:
                errors.append("Invalid local-to-real key mapping")
            elif index[local].get("issue_key") and index[local]["issue_key"] != issue:
                errors.append(f"{local}: key mapping contradicts issue_key")
    return errors


def main():
    try:
        graph = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
        errors = validate(graph)
    except (IndexError, OSError, ValueError) as exc:
        errors = [str(exc)]
    print(json.dumps({"structurally_valid": not errors, "errors": errors,
                      "authorization_or_readiness_verified": False}, ensure_ascii=False))
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
