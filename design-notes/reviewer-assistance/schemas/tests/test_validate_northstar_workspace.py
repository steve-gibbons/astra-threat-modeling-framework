import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from validate_northstar_workspace import (
    duplicate_values,
    semantic_errors,
    supersession_errors,
    supersession_warnings,
    load_schema,
    schema_errors,
)


class SemanticValidationTests(unittest.TestCase):
    def setUp(self):
        self.allowed = {
            "source": {"F-01", "F-02"},
            "resource": {"R-01"},
            "component": {"E-04"},
            "claim": {"C-AI-01", "C-AI-02", "C-AI-03"},
            "data_category": {"D-01"},
            "disposition": set(),
        }

    def valid_relationship(self):
        return {
            "relationship_id": "X-TEST-01",
            "from": {"object_type": "component", "object_id": "E-04"},
            "relationship": "supports_reference_pattern",
            "to": {"object_type": "resource", "object_id": "R-01"},
            "basis": "F-01 §2 supports this illustrative link",
            "source_ids": ["F-01"],
        }

    def supersedes(self, rid, newer, older, kind="claim"):
        return {
            "schema_version": "0.1.0",
            "relationship_id": rid,
            "from": {"object_type": kind, "object_id": newer},
            "relationship": "supersedes",
            "to": {"object_type": kind, "object_id": older},
            "basis": "F-01 documents the correction",
            "source_ids": ["F-01"],
            "epistemic_status": "documented_claim",
            "interpretation": "The newer statement corrects the earlier statement.",
            "supersession_reason": "The newer statement corrects the earlier statement.",
            "recorded_at": "2026-12-25T12:00:00Z",
            "recorded_by": "human_reviewer",
        }

    def test_valid_typed_endpoints_and_provenance(self):
        self.assertEqual(semantic_errors([self.valid_relationship()], self.allowed), [])

    def test_dangling_typed_endpoint_is_reported(self):
        item = self.valid_relationship()
        item["to"]["object_id"] = "R-MISSING"
        self.assertTrue(any("unresolved to endpoint" in e for e in semantic_errors([item], self.allowed)))

    def test_missing_provenance_is_reported(self):
        item = self.valid_relationship()
        item["source_ids"] = []
        self.assertTrue(any("source_ids must not be empty" in e for e in semantic_errors([item], self.allowed)))

    def test_unknown_source_is_reported(self):
        item = self.valid_relationship()
        item["source_ids"] = ["F-99"]
        item["basis"] = "F-99 was supplied"
        self.assertTrue(any("unresolved source_id F-99" in e for e in semantic_errors([item], self.allowed)))

    def test_provenance_must_be_visible_in_basis(self):
        item = self.valid_relationship()
        item["basis"] = "A source was supplied"
        self.assertTrue(any("absent from basis text" in e for e in semantic_errors([item], self.allowed)))

    def test_duplicate_ids_are_detected(self):
        self.assertEqual(duplicate_values(["X-01", "X-02", "X-01"]), {"X-01"})

    def test_cross_type_identifier_collision_is_detected(self):
        ids_across_types = ["F-01", "R-01", "E-01", "F-01"]
        self.assertEqual(duplicate_values(ids_across_types), {"F-01"})

    def test_data_category_endpoint_resolves_as_first_class_object(self):
        item = self.valid_relationship()
        item["to"] = {"object_type": "data_category", "object_id": "D-01"}
        self.assertEqual(semantic_errors([item], self.allowed), [])

    def test_supersession_schema_requires_reason_and_attribution(self):
        edge = self.supersedes("X-SUP-SCHEMA", "C-AI-02", "C-AI-01")
        schema = load_schema("cross-reference.schema.json")
        self.assertEqual(schema_errors(edge, schema), [])
        del edge["recorded_by"]
        self.assertTrue(any("recorded_by" in error for error in schema_errors(edge, schema)))

    def test_acyclic_supersession_chain_is_valid(self):
        edges = [
            self.supersedes("X-SUP-02", "C-AI-03", "C-AI-02"),
            self.supersedes("X-SUP-01", "C-AI-02", "C-AI-01"),
        ]
        self.assertEqual(supersession_errors(edges), [])

    def test_supersession_cycle_is_rejected(self):
        edges = [
            self.supersedes("X-SUP-01", "C-AI-02", "C-AI-01"),
            self.supersedes("X-SUP-02", "C-AI-01", "C-AI-02"),
        ]
        self.assertTrue(any("supersession cycle detected" in e for e in supersession_errors(edges)))

    def test_self_supersession_is_rejected(self):
        edge = self.supersedes("X-SUP-SELF", "C-AI-01", "C-AI-01")
        self.assertTrue(any("cannot supersede itself" in e for e in supersession_errors([edge])))

    def test_cross_type_supersession_is_rejected(self):
        edge = self.supersedes("X-SUP-TYPE", "C-AI-02", "F-01", kind="claim")
        edge["to"]["object_type"] = "source"
        self.assertTrue(any("same object_type" in e for e in supersession_errors([edge])))

    def test_branching_history_is_reported_not_silently_resolved(self):
        edges = [
            self.supersedes("X-SUP-A", "C-AI-02", "C-AI-01"),
            self.supersedes("X-SUP-B", "C-AI-03", "C-AI-01"),
        ]
        warnings = supersession_warnings(edges)
        self.assertEqual(len(warnings), 1)
        self.assertIn("human adjudication is required", warnings[0])


if __name__ == "__main__":
    unittest.main()
