import json
import sys
import unittest
from datetime import datetime, timezone

sys.path.insert(0, "tools")
from show_export import csv_cell, export_run_of_show_csv, export_run_of_show_json


class TestShowExport(unittest.TestCase):
    def test_csv_cell_guards_formulas(self):
        self.assertEqual(csv_cell("=Q&A"), "'=Q&A")
        self.assertEqual(csv_cell("Intro"), "Intro")

    def test_export_validates_and_escapes(self):
        segments = [
            {"name": "=Intro", "minutes": 10, "owner": "@host"},
            {"name": "Demo", "minutes": 35, "owner": "speaker"},
            {"name": "Q and A", "minutes": 15, "owner": "mod"},
        ]
        lines = export_run_of_show_csv(segments, 60).strip().splitlines()
        self.assertEqual(lines[0], "order,start_min,minutes,name,owner")
        self.assertEqual(lines[1], "1,0,10,'=Intro,'@host")
        self.assertEqual(lines[3], "3,45,15,Q and A,mod")

        start = datetime(2027, 1, 15, 17, 0, tzinfo=timezone.utc)
        parsed = json.loads(export_run_of_show_json(segments, 60, start))
        self.assertEqual(parsed["scheduled_minutes"], 60)
        self.assertIn("7d", parsed["reminders"])

        with self.assertRaises(ValueError):
            export_run_of_show_csv([{"name": "Intro", "minutes": 70, "owner": "host"}], 60)


if __name__ == "__main__":
    unittest.main()
