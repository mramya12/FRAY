import tempfile
import unittest
from pathlib import Path

import fray


HEADER = "Date,Size,Type,Mode,UID,GID,Meta,File Name\n"


class MactimeAdapterTests(unittest.TestCase):
    def write_csv(self, folder, name, body):
        path = Path(folder) / name
        path.write_text(HEADER + body, encoding="utf-8")
        return path

    def test_import_mactime_maps_macb_flags(self):
        with tempfile.TemporaryDirectory() as folder:
            source = self.write_csv(
                folder,
                "timeline.csv",
                '2026-12-20T08:21:04Z,42,macb,r/rrw-r--r--,1000,1000,13,"/Documents/incident-notes.txt"\n',
            )
            records = fray.load_mactime_csv(source)
            self.assertEqual(len(records), 4)
            self.assertEqual(
                [record["timestamp_kind"] for record in records],
                ["modified", "accessed", "changed", "born"],
            )
            self.assertEqual(records[0]["metadata"]["meta_address"], "13")

    def test_timestamp_test_comparison_detects_modified_and_changed(self):
        with tempfile.TemporaryDirectory() as folder:
            baseline = self.write_csv(
                folder,
                "clean.csv",
                '2026-12-20T08:21:04Z,42,macb,r/rrw-r--r--,1000,1000,13,"/Documents/incident-notes.txt"\n',
            )
            candidate = self.write_csv(
                folder,
                "candidate.csv",
                '2001-01-01T00:00:00Z,42,m...,r/rrw-r--r--,1000,1000,13,"/Documents/incident-notes.txt"\n'
                '2026-12-20T08:21:04Z,42,.a.b,r/rrw-r--r--,1000,1000,13,"/Documents/incident-notes.txt"\n'
                '2026-12-20T08:25:07Z,42,..c.,r/rrw-r--r--,1000,1000,13,"/Documents/incident-notes.txt"\n',
            )
            report = fray.compare_mactime_files(baseline, candidate)
            self.assertEqual(report["summary"]["matched_file_entries"], 1)
            self.assertEqual(report["summary"]["findings_total"], 1)
            finding = report["findings"][0]
            self.assertEqual(finding["path"], "/Documents/incident-notes.txt")
            self.assertIn("modified", finding["changed_fields"])
            self.assertIn("metadata_changed", finding["changed_fields"])

    def test_mactime_import_rejects_timezone_less_date(self):
        with tempfile.TemporaryDirectory() as folder:
            source = self.write_csv(
                folder,
                "bad.csv",
                '2026-12-20 08:21:04,42,macb,r/rrw-r--r--,1000,1000,13,"/file.txt"\n',
            )
            with self.assertRaises(ValueError):
                fray.load_mactime_csv(source)


if __name__ == "__main__":
    unittest.main()
