"""Prevent curated scientific claims from silently losing their provenance."""

import tempfile
import unittest
from pathlib import Path

from src.scientific_discovery_report import validate_claims


class ScientificDiscoveryReportTests(unittest.TestCase):
    def test_curated_claim_keeps_the_original_page_line_and_hash(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "paper.md").write_text("<!-- page 4 -->\nA checked observation.\n## References\nOther text", encoding="utf-8")
            papers = {"p": {"source_path": "paper.md", "paper_url": "https://example.test/p", "source_sha256": "known-hash"}}
            claims = [{"id": "E1", "paper_id": "p", "anchor": "checked observation"}]
            result = validate_claims(root, papers, claims)
            self.assertEqual((result[0]["page"], result[0]["line"]), (4, 2))
            self.assertEqual(result[0]["source_sha256"], "known-hash")

    def test_reference_only_anchor_cannot_support_a_curated_body_claim(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "paper.md").write_text("Body\n## References\nConformal title", encoding="utf-8")
            papers = {"p": {"source_path": "paper.md"}}
            with self.assertRaises(ValueError):
                validate_claims(root, papers, [{"id": "E1", "paper_id": "p", "anchor": "Conformal title"}])


if __name__ == "__main__":
    unittest.main()
