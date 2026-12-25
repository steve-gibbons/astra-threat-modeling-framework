#!/usr/bin/env python3
"""Validate the complete Northstar resource and cross-reference migration."""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[3]
SCHEMA_DIR = ROOT / "design-notes/reviewer-assistance/schemas"
FIXTURE_DIR = ROOT / "design-notes/reviewer-assistance/examples/synthetic-claims-agent"
SUBSET_DIR = SCHEMA_DIR / "examples/northstar-subset"
MIGRATION_DIR = SCHEMA_DIR / "examples/northstar-complete"

# D-01 occurs as a typed endpoint in original X-08, but this prototype has no
# standalone data-category record/schema. Keep this exception explicit.
DECLARED_FIXTURE_ENDPOINTS = {"data_category": {"D-01"}}


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def load_schema(name: str) -> dict[str, Any]:
    schema = load_json(SCHEMA_DIR / name)
    Draft202012Validator.check_schema(schema)
    return schema


def schema_errors(instance: dict[str, Any], schema: dict[str, Any]) -> list[str]:
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    return [
        f"{'/'.join(map(str, error.absolute_path)) or '<root>'}: {error.message}"
        for error in validator.iter_errors(instance)
    ]


def duplicate_values(values: list[str]) -> set[str]:
    counts = Counter(values)
    return {value for value, count in counts.items() if count > 1}


def semantic_errors(
    relationships: list[dict[str, Any]],
    allowed_by_type: dict[str, set[str]],
) -> list[str]:
    errors: list[str] = []
    seen_ids: set[str] = set()
    for relationship in relationships:
        rid = relationship.get("relationship_id", "<missing-id>")
        if rid in seen_ids:
            errors.append(f"{rid}: duplicate relationship_id")
        seen_ids.add(rid)

        source_ids = relationship.get("source_ids") or []
        if not source_ids:
            errors.append(f"{rid}: source_ids must not be empty")
        for source_id in source_ids:
            if source_id not in allowed_by_type.get("source", set()):
                errors.append(f"{rid}: unresolved source_id {source_id}")
            if source_id not in relationship.get("basis", ""):
                errors.append(f"{rid}: source_id {source_id} is absent from basis text")

        for side in ("from", "to"):
            endpoint = relationship.get(side) or {}
            object_type = endpoint.get("object_type")
            object_id = endpoint.get("object_id")
            if not object_type or not object_id:
                errors.append(f"{rid}: {side} endpoint is incomplete")
                continue
            if object_id not in allowed_by_type.get(object_type, set()):
                errors.append(
                    f"{rid}: unresolved {side} endpoint {object_type}:{object_id}"
                )
    return errors


def main() -> int:
    failures: list[str] = []
    resource_schema = load_schema("resource.schema.json")
    xref_schema = load_schema("cross-reference.schema.json")

    original_resources = yaml.safe_load(
        (FIXTURE_DIR / "04-resource-catalogue.yaml").read_text(encoding="utf-8")
    )["resources"]
    original_xrefs = yaml.safe_load(
        (FIXTURE_DIR / "06-cross-reference-register.yaml").read_text(encoding="utf-8")
    )["cross_reference_register"]["relationships"]

    resource_paths = sorted(MIGRATION_DIR.glob("resource-R-*.json"))
    xref_paths = sorted(MIGRATION_DIR.glob("cross-reference-X-*.json"))
    resources = [load_json(path) for path in resource_paths]
    relationships = [load_json(path) for path in xref_paths]

    for path, record in zip(resource_paths, resources):
        for error in schema_errors(record, resource_schema):
            failures.append(f"{path.name}: {error}")
    for path, record in zip(xref_paths, relationships):
        for error in schema_errors(record, xref_schema):
            failures.append(f"{path.name}: {error}")

    original_resource_ids = {item["id"] for item in original_resources}
    migrated_resource_ids = {item["resource_id"] for item in resources}
    if original_resource_ids != migrated_resource_ids:
        failures.append(
            "resource ID parity failure: "
            f"missing={sorted(original_resource_ids - migrated_resource_ids)}, "
            f"extra={sorted(migrated_resource_ids - original_resource_ids)}"
        )

    original_xref_ids = {item["id"] for item in original_xrefs}
    migrated_xref_ids = {item["relationship_id"] for item in relationships}
    if original_xref_ids != migrated_xref_ids:
        failures.append(
            "cross-reference ID parity failure: "
            f"missing={sorted(original_xref_ids - migrated_xref_ids)}, "
            f"extra={sorted(migrated_xref_ids - original_xref_ids)}"
        )

    for label, ids in (
        ("resource", [item["resource_id"] for item in resources]),
        ("relationship", [item["relationship_id"] for item in relationships]),
    ):
        duplicates = duplicate_values(ids)
        if duplicates:
            failures.append(f"{label} duplicate IDs: {sorted(duplicates)}")

    source_records = [
        load_json(path) for path in sorted(SUBSET_DIR.glob("source-F*.json"))
    ]
    source_ids = {item["source_id"] for item in source_records}
    entity_text = (
        FIXTURE_DIR / "02-extraction-and-entity-register.md"
    ).read_text(encoding="utf-8")
    claim_text = (
        FIXTURE_DIR / "07-contradiction-and-evidence-gap-register.md"
    ).read_text(encoding="utf-8")
    component_ids = set(re.findall(r"\|\s*(E-\d+)\s*\|", entity_text))
    claim_ids = set(re.findall(r"\|\s*(C-[A-Z0-9-]+)\s*\|", claim_text))

    allowed_by_type = {
        "source": source_ids,
        "resource": migrated_resource_ids,
        "component": component_ids,
        "claim": claim_ids,
        "data_category": DECLARED_FIXTURE_ENDPOINTS["data_category"],
    }
    failures.extend(semantic_errors(relationships, allowed_by_type))

    workspace_id_values = (
        [item["source_id"] for item in source_records]
        + [item["resource_id"] for item in resources]
        + [item["relationship_id"] for item in relationships]
        + re.findall(r"\\|\\s*(E-\\d+)\\s*\\|", entity_text)
        + re.findall(r"\\|\\s*(C-[A-Z0-9-]+)\\s*\\|", claim_text)
        + sorted(DECLARED_FIXTURE_ENDPOINTS["data_category"])
    )
    global_duplicates = duplicate_values(workspace_id_values)
    if global_duplicates:
        failures.append(f"workspace-wide duplicate IDs: {sorted(global_duplicates)}")

    if failures:
        print("FAIL")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("PASS")
    print(f"Resources: {len(resources)} / {len(original_resources)} migrated and schema-valid")
    print(f"Cross-references: {len(relationships)} / {len(original_xrefs)} migrated and schema-valid")
    print(f"Source IDs available: {len(source_ids)}")
    print(f"Component IDs resolved: {len(component_ids)}")
    print(f"Claim IDs resolved: {len(claim_ids)}")
    print("All cross-reference endpoints and provenance references resolved.")
    print("D-01 is an explicit fixture endpoint exception, not a standalone record.")
    print("Supersession cycles are not tested: schema 0.1.0 has no supersession field.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
