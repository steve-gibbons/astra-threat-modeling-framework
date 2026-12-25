#!/usr/bin/env python3
"""Validate the Northstar reviewer-assistance schema migration and graph semantics."""
from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[3]
SCHEMA_DIR = ROOT / "design-notes/reviewer-assistance/schemas"
FIXTURE_DIR = ROOT / "design-notes/reviewer-assistance/examples/synthetic-claims-agent"
SUBSET_DIR = SCHEMA_DIR / "examples/northstar-subset"
MIGRATION_DIR = SCHEMA_DIR / "examples/northstar-complete"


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


def supersession_errors(relationships: list[dict[str, Any]]) -> list[str]:
    """Check directed successor-to-predecessor edges for type errors and cycles."""
    errors: list[str] = []
    graph: dict[tuple[str, str], set[tuple[str, str]]] = defaultdict(set)
    edge_pairs: set[tuple[tuple[str, str], tuple[str, str]]] = set()

    for item in relationships:
        if item.get("relationship") != "supersedes":
            continue
        rid = item.get("relationship_id", "<missing-id>")
        newer = item.get("from") or {}
        older = item.get("to") or {}
        newer_key = (newer.get("object_type", ""), newer.get("object_id", ""))
        older_key = (older.get("object_type", ""), older.get("object_id", ""))

        if newer_key[0] != older_key[0]:
            errors.append(f"{rid}: supersession endpoints must have the same object_type")
            continue
        if newer_key == older_key:
            errors.append(f"{rid}: an object cannot supersede itself")
            continue

        pair = (newer_key, older_key)
        if pair in edge_pairs:
            errors.append(f"{rid}: duplicate supersession edge {newer_key} -> {older_key}")
        edge_pairs.add(pair)
        graph[newer_key].add(older_key)

    state: dict[tuple[str, str], int] = {}
    stack: list[tuple[str, str]] = []
    reported_cycles: set[tuple[tuple[str, str], ...]] = set()

    def visit(node: tuple[str, str]) -> None:
        state[node] = 1
        stack.append(node)
        for predecessor in graph.get(node, set()):
            if state.get(predecessor, 0) == 0:
                visit(predecessor)
            elif state.get(predecessor) == 1:
                cycle_start = stack.index(predecessor)
                cycle = tuple(stack[cycle_start:] + [predecessor])
                if cycle not in reported_cycles:
                    rendered = " -> ".join(f"{kind}:{object_id}" for kind, object_id in cycle)
                    errors.append(f"supersession cycle detected: {rendered}")
                    reported_cycles.add(cycle)
        stack.pop()
        state[node] = 2

    for node in list(graph):
        if state.get(node, 0) == 0:
            visit(node)
    return errors


def supersession_warnings(relationships: list[dict[str, Any]]) -> list[str]:
    """Report branching histories without treating them as automatic failures."""
    successors_by_predecessor: dict[tuple[str, str], set[tuple[str, str]]] = defaultdict(set)
    for item in relationships:
        if item.get("relationship") != "supersedes":
            continue
        newer = item.get("from") or {}
        older = item.get("to") or {}
        predecessor = (older.get("object_type", ""), older.get("object_id", ""))
        successor = (newer.get("object_type", ""), newer.get("object_id", ""))
        successors_by_predecessor[predecessor].add(successor)

    warnings = []
    for predecessor, successors in sorted(successors_by_predecessor.items()):
        if len(successors) > 1:
            names = ", ".join(f"{kind}:{object_id}" for kind, object_id in sorted(successors))
            warnings.append(
                f"branching supersession history for {predecessor[0]}:{predecessor[1]} "
                f"has successors {names}; human adjudication is required"
            )
    return warnings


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

    errors.extend(supersession_errors(relationships))
    return errors


def main() -> int:
    failures: list[str] = []
    for schema_path in sorted(SCHEMA_DIR.glob("*.schema.json")):
        load_schema(schema_path.name)
    resource_schema = load_schema("resource.schema.json")
    xref_schema = load_schema("cross-reference.schema.json")
    data_category_schema = load_schema("data-category.schema.json")

    original_resources = yaml.safe_load(
        (FIXTURE_DIR / "04-resource-catalogue.yaml").read_text(encoding="utf-8")
    )["resources"]
    original_xrefs = yaml.safe_load(
        (FIXTURE_DIR / "06-cross-reference-register.yaml").read_text(encoding="utf-8")
    )["cross_reference_register"]["relationships"]

    resource_paths = sorted(MIGRATION_DIR.glob("resource-R-*.json"))
    xref_paths = sorted(MIGRATION_DIR.glob("cross-reference-X-*.json"))
    data_category_paths = sorted(MIGRATION_DIR.glob("data-category-*.json"))
    resources = [load_json(path) for path in resource_paths]
    relationships = [load_json(path) for path in xref_paths]
    data_categories = [load_json(path) for path in data_category_paths]

    for path, record in zip(resource_paths, resources):
        for error in schema_errors(record, resource_schema):
            failures.append(f"{path.name}: {error}")
    for path, record in zip(xref_paths, relationships):
        for error in schema_errors(record, xref_schema):
            failures.append(f"{path.name}: {error}")
    for path, record in zip(data_category_paths, data_categories):
        for error in schema_errors(record, data_category_schema):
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
        ("data category", [item["data_category_id"] for item in data_categories]),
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
    data_category_ids = {item["data_category_id"] for item in data_categories}
    for category in data_categories:
        category_id = category["data_category_id"]
        category_source_ids = list(category.get("source_ids", []))
        category_source_ids.extend((category.get("classification") or {}).get("source_ids", []))
        for source_id in category_source_ids:
            if source_id not in source_ids:
                failures.append(f"{category_id}: unresolved source_id {source_id}")

    allowed_by_type = {
        "source": source_ids,
        "resource": migrated_resource_ids,
        "component": component_ids,
        "claim": claim_ids,
        "data_category": data_category_ids,
        "disposition": set(),
    }
    failures.extend(semantic_errors(relationships, allowed_by_type))

    workspace_id_values = (
        [item["source_id"] for item in source_records]
        + [item["resource_id"] for item in resources]
        + [item["relationship_id"] for item in relationships]
        + [item["data_category_id"] for item in data_categories]
        + sorted(component_ids)
        + sorted(claim_ids)
    )
    global_duplicates = duplicate_values(workspace_id_values)
    if global_duplicates:
        failures.append(f"workspace-wide duplicate IDs: {sorted(global_duplicates)}")

    warnings = supersession_warnings(relationships)
    if failures:
        print("FAIL")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("PASS")
    print(f"Resources: {len(resources)} / {len(original_resources)} migrated and schema-valid")
    print(f"Cross-references: {len(relationships)} / {len(original_xrefs)} migrated and schema-valid")
    print(f"Data categories: {len(data_categories)} schema-valid")
    print(f"Source IDs available: {len(source_ids)}")
    print(f"Component IDs resolved: {len(component_ids)}")
    print(f"Claim IDs resolved: {len(claim_ids)}")
    print("All cross-reference endpoints and provenance references resolved.")
    print(f"Supersession graph: {sum(1 for item in relationships if item.get('relationship') == 'supersedes')} edges; no cycles.")
    for warning in warnings:
        print(f"WARNING: {warning}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
