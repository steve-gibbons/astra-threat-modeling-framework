import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from validate_northstar_workspace import duplicate_values, semantic_errors


class SemanticValidationTests(unittest.TestCase):
    def setUp(self):
        self.allowed = {
            "source": {"F-01", "F-02"},
            "resource": {"R-01"},
            "component": {"E-04"},
            "claim": {"C-AI-01"},
            "data_category": {"D-01"},
        }

    def valid_relationship(self):
        return {
            "relationship_id": "X-TEST-01",
            "from": {"object_type": "component", "object_id": "E-04"},
            "to": {"object_type": "resource", "object_id": "R-01"},
            "basis": "F-01 §2 supports this illustrative link",
            "source_ids": ["F-01"],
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


if __name__ == "__main__":
    unittest.main()
