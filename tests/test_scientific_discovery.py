"""Checks against inflated modality counts and reference-only evidence."""

import unittest

from src.scientific_discovery import body_lines, evidence_matches, modality_summary, FEATURES


class ScientificDiscoveryTests(unittest.TestCase):
    def test_references_do_not_create_method_evidence(self):
        lines = body_lines("<!-- page 1 -->\nOur segmentation model.\n## References\nConformal prediction for MRI.")
        self.assertFalse(evidence_matches(lines, {"conformal": FEATURES["conformal"]})["conformal"])

    def test_match_keeps_original_page_and_line(self):
        lines = body_lines("<!-- page 2 -->\nModel description\n<!-- page 3 -->\nExternal validation is future work.")
        hit = evidence_matches(lines, {"external": FEATURES["external_evaluation"]})["external"][0]
        self.assertEqual((hit["page"], hit["line"]), (3, 4))
        self.assertIn("future work", hit["context"])

    def test_multimodal_memberships_do_not_inflate_unique_denominator(self):
        features = {k: False for k in FEATURES}
        paper = {"modalities": ["MRI", "CT-XRay"], "body_words": 10, "features": features,
                 "abstract_features": features, "review_features": features}
        summaries = {r["modality"]: r for r in modality_summary([paper])}
        self.assertEqual(summaries["ALL_UNIQUE"]["papers"], 1)
        self.assertEqual(summaries["MRI"]["papers"], 1)
        self.assertEqual(summaries["CT-XRay"]["papers"], 1)

    def test_bibliography_heading_with_bold_and_section_number(self):
        self.assertEqual(len(body_lines("Body\n## 6 References\nCitation")), 1)
        self.assertEqual(len(body_lines("Body\n**References**\nCitation")), 1)

    def test_page_is_unknown_when_source_has_no_marker(self):
        self.assertIsNone(body_lines("A sentence")[0][1])

    def test_conformal_calibration_is_found_but_physical_patch_is_not(self):
        pattern = {"conformal": FEATURES["conformal"]}
        self.assertTrue(evidence_matches(body_lines("Split conformal calibration."), pattern)["conformal"])
        self.assertFalse(evidence_matches(body_lines("A conformal ultrasound patch."), pattern)["conformal"])


if __name__ == "__main__":
    unittest.main()
