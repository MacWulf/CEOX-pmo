#!/usr/bin/env python3
"""Verify Round 4 branch, frozen-input, skill-source, and session-index provenance."""
from __future__ import annotations

import hashlib
import io
import json
import subprocess
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ROUND = "evaluation/phase-reconciliation/round-4"
BASE = "8832b9880a7dc1397f8e2159a6a0afcef35a0f2b"
BRANCHES = {
    "experiment/r4-00-control": "936ad57f2a69848d84666a83e1063dd6d8f75526",
    "experiment/r4-01-project-roles": "79bdcdf1719297d7881293bc900233791f1e2588",
    "experiment/r4-02-requirement-authority": "73be1bf20cea077a95228ab344d5dc48d87beb02",
    "experiment/r4-03-phase-oracle": "673f54deb36fb4f741a6e5b084601c8bfa4c2185",
    "experiment/r4-04-connector-preflight": "30b6b374e8b6a26429dd46a1f888bb46148047de",
    "experiment/r4-05-roles-authority": "9decc6703171d17569269c57555a79595a2f3782",
    "experiment/r4-06-roles-authority-phase": "f08f8c36640da95110b7179d316443d696f6271c",
    "experiment/r4-07-combined": "1536337972285e8b1cd31d4171e3fd6942c0ba68",
}
INPUTS = (
    "worker-prompt.md",
    "shared/agent-fixture-setup-v1.json",
    "shared/frozen-expectations-v1.json",
    "shared/frozen-inputs-v1.json",
)
SKILL_NAMES = (
    "ceox-business-analyst",
    "ceox-jira-governance",
    "ceox-ticket-architect",
    "ceox-ticket-writer",
)


def git(*args: str, text: bool = True) -> str | bytes:
    result = subprocess.run(
        ["git", *args], cwd=ROOT, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE
    )
    return result.stdout.decode("utf-8").strip() if text else result.stdout


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def show(ref: str, path: str) -> bytes:
    return git("show", f"{ref}:{path}", text=False)  # type: ignore[return-value]


def main() -> int:
    merge_base = git("merge-base", "--octopus", *[f"origin/{b}" for b in BRANCHES])
    variants: dict[str, dict[str, object]] = {}
    common_input_hashes: dict[str, str] | None = None
    common_skill_map: dict[str, str] | None = None
    declared_package_hashes: set[str] = set()
    declared_sources: set[str] = set()
    all_file_maps_match = True
    all_sources_match = True
    all_package_scopes_match = True
    payload_digest_matches = True
    source_archive_file_maps_match = True
    source_archive = git(
        "archive", "--format=tar", BASE,
        ".agents/skills/ceox-business-analyst",
        ".agents/skills/ceox-jira-governance",
        ".agents/skills/ceox-ticket-architect",
        ".agents/skills/ceox-ticket-writer",
        text=False,
    )
    with tarfile.open(fileobj=io.BytesIO(source_archive), mode="r:") as archive:
        archive_files = {
            member.name: archive.extractfile(member).read()
            for member in archive.getmembers()
            if member.isfile() and archive.extractfile(member) is not None
        }

    for branch, start_sha in BRANCHES.items():
        run_id = branch.removeprefix("experiment/r4-")
        ref = f"origin/{branch}"
        current_head = git("rev-parse", ref)
        input_hashes = {path: sha(show(ref, f"{ROUND}/{path}")) for path in INPUTS}
        if common_input_hashes is None:
            common_input_hashes = input_hashes
        inputs_match = input_hashes == common_input_hashes

        tree_paths = git("ls-tree", "-r", "--name-only", ref).splitlines()
        manifest_paths = [
            path for path in tree_paths
            if path.startswith(f"{ROUND}/runs/")
            and path.endswith(("package-manifest.json", "package-manifest-a.json", "package-manifest-b.json"))
        ]
        if len(manifest_paths) != 2:
            raise RuntimeError(f"Expected two package manifests for {branch}, found {manifest_paths}")
        manifests = [json.loads(show(ref, path)) for path in manifest_paths]
        maps_match = all(m["files_sha256"] == manifests[0]["files_sha256"] for m in manifests)
        sources_match = all(m["source_sha"] == BASE for m in manifests)
        scopes_match = all(
            set(m["skill_names"]) == set(SKILL_NAMES)
            and int(m["file_count"]) == len(m["files_sha256"])
            and all(path.startswith(tuple(f".agents/skills/{name}/" for name in SKILL_NAMES))
                    for path in m["files_sha256"])
            for m in manifests
        )
        if common_skill_map is None:
            common_skill_map = manifests[0]["files_sha256"]
        maps_match = maps_match and manifests[0]["files_sha256"] == common_skill_map
        for manifest in manifests:
            declared_package_hashes.add(manifest["package_sha256"])
            declared_sources.add(manifest["source_sha"])
        package_hashes = manifests[0]["files_sha256"]
        archive_hashes = {
            path: sha(archive_files[path])
            for path in package_hashes
            if path in archive_files
        }
        file_source_match = archive_hashes == package_hashes and len(archive_hashes) == 36
        payload_digest_input = "\n".join(
            f"{name}\0{digest}" for name, digest in package_hashes.items()
        ).encode("utf-8")
        recomputed_package_hash = sha(payload_digest_input)
        payload_matches = recomputed_package_hash == manifests[0]["package_sha256"]
        source_archive_file_maps_match &= file_source_match
        payload_digest_matches &= payload_matches
        maps_match = maps_match and file_source_match and payload_matches
        all_file_maps_match &= maps_match
        all_sources_match &= sources_match
        all_package_scopes_match &= scopes_match

        evidence_branch = current_head
        session_index_path = f"{ROUND}/runs/{run_id}/worker-session-index.json"
        try:
            local_index = ROOT / session_index_path
            index_bytes = local_index.read_bytes() if branch == "experiment/r4-07-combined" and local_index.exists() else show(ref, session_index_path)
            index = json.loads(index_bytes)
            context_flags = [w.get("inherited_agents_context_visible") for w in index.get("workers", [])]
            worker_count = len(index.get("workers", []))
        except (subprocess.CalledProcessError, json.JSONDecodeError):
            context_flags = []
            worker_count = 0
        variants[branch] = {
            "original_variant_head": start_sha,
            "current_remote_head_at_audit": evidence_branch,
            "common_worker_input_hashes": input_hashes,
            "frozen_inputs_match_all_variants": inputs_match,
            "manifest_count": len(manifests),
            "manifest_sources_match_common_base": sources_match,
            "manifest_file_map_matches_common_base": file_source_match,
            "manifest_file_maps_identical_across_variants": maps_match,
            "manifest_package_digest_recomputed_from_files": recomputed_package_hash,
            "manifest_package_digest_matches_recomputed": payload_matches,
            "package_scope_is_four_ceox_skills_only": scopes_match,
            "declared_package_hashes": [m["package_sha256"] for m in manifests],
            "skill_entrypoint_hashes": {
                name: manifests[0]["files_sha256"][f".agents/skills/{name}/SKILL.md"]
                for name in SKILL_NAMES
            },
            "session_worker_count": worker_count,
            "inherited_agents_context_visible_per_worker": context_flags,
        }

    result = {
        "audit_kind": "read-only provenance audit; no behavior rerun",
        "remote_head_snapshot_scope": "Captured after session-evidence commits on branches 00-06 and the initial audit publication on 07, before the final PMOS status-receipt publication on 07.",
        "common_start_sha": BASE,
        "octopus_merge_base_of_current_remote_heads": merge_base,
        "all_worker_inputs_identical": all(
            v["frozen_inputs_match_all_variants"] for v in variants.values()
        ),
        "all_package_manifests_claim_common_source_sha": all_sources_match and declared_sources == {BASE},
        "all_36_file_hashes_match_common_source_and_each_other": all_file_maps_match,
        "git_archive_reconstruction_matches_all_manifest_file_hashes": source_archive_file_maps_match,
        "package_content_digest_recomputed_from_manifest_files": payload_digest_matches,
        "all_packages_claim_four_ceox_skills_only": all_package_scopes_match,
        "declared_package_sha256_values": sorted(declared_package_hashes),
        "package_archive_bytes_retained_from_worker_handoff": False,
        "package_content_sha256_independently_recomputed": payload_digest_matches,
        "runtime_skill_activation_verified": False,
        "host_filesystem_isolation_verified": False,
        "worker_inherited_agents_context_visible": True,
        "variants": variants,
        "limitations": [
            "The manifest file hashes and package content digest are independently recomputed from a fresh git archive of the declared source SHA; the exact package bytes at each worker handoff were not retained.",
            "Session logs show user-provided AGENTS instructions in each worker context; no file read is needed to establish context exposure.",
            "Worker file access is not proof of automatic skill activation or host-level filesystem containment.",
        ],
    }
    out = ROOT / ROUND / "source-provenance-audit.json"
    out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({
        "all_worker_inputs_identical": result["all_worker_inputs_identical"],
        "all_36_file_hashes_match_common_source_and_each_other": all_file_maps_match,
        "git_archive_reconstruction_matches_all_manifest_file_hashes": source_archive_file_maps_match,
        "package_content_digest_recomputed_from_manifest_files": payload_digest_matches,
        "all_packages_claim_four_ceox_skills_only": all_package_scopes_match,
        "runtime_skill_activation_verified": False,
        "host_filesystem_isolation_verified": False,
        "output": out.relative_to(ROOT).as_posix(),
    }, indent=2))
    return 0 if all_file_maps_match and all_sources_match and all_package_scopes_match else 1


if __name__ == "__main__":
    raise SystemExit(main())
