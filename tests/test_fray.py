import tempfile
import unittest
from pathlib import Path

import fray


class FRAYScenarioTests(unittest.TestCase):
    def analyze(self, scenario, tolerance=10):
        records = fray.build_scenario(scenario)
        # Exercise the same validation path used by the CLI via a temporary JSONL file.
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "evidence.jsonl"
            fray.write_jsonl(records, path)
            loaded = fray.load_events(path)
            return fray.analyze_events(loaded, tolerance)

    def categories(self, report):
        return {finding["category"] for finding in report["findings"]}

    def test_clean_baseline_has_no_findings(self):
        report = self.analyze("clean")
        self.assertEqual(report["summary"]["findings_total"], 0)

    def test_timestamp_conflict_is_detected(self):
        report = self.analyze("timestamp_conflict")
        self.assertIn("CROSS_SOURCE_TIMESTAMP_DISAGREEMENT", self.categories(report))

    def test_stable_clock_offset_is_classified_separately(self):
        report = self.analyze("clock_offset")
        self.assertIn("POSSIBLE_SOURCE_CLOCK_OFFSET", self.categories(report))
        self.assertNotIn("CROSS_SOURCE_TIMESTAMP_DISAGREEMENT", self.categories(report))

    def test_missing_expected_source_is_detected(self):
        report = self.analyze("missing_record")
        self.assertIn("MISSING_EXPECTED_SOURCE", self.categories(report))

    def test_causal_order_conflict_is_detected(self):
        report = self.analyze("ordering_conflict")
        self.assertIn("CAUSAL_ORDER_CONFLICT", self.categories(report))

    def test_timezone_is_required(self):
        with self.assertRaises(ValueError):
            fray.parse_timestamp("2026-12-01T10:00:00")


if __name__ == "__main__":
    unittest.main()
