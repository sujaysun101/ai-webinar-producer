import unittest
import sys

sys.path.insert(0, "tools")
from show_schedule import Segment, find_overlaps, reminder_times, validate_show


class TestShowSchedule(unittest.TestCase):
    def test_validate_basic(self):
        ok = [Segment("intro", 0, 10), Segment("demo", 10, 20)]
        self.assertEqual(validate_show(ok), [])
        bad = [Segment("intro", 0, 10), Segment("demo", 5, 20)]
        self.assertEqual(len(validate_show(bad)), 1)

    def test_catches_out_of_order_and_non_adjacent_overlaps(self):
        segs = [
            Segment("qa", 20, 10),
            Segment("keynote", 0, 25),
            Segment("poll", 10, 5),
        ]
        overlaps = find_overlaps(segs)
        self.assertEqual(
            overlaps,
            [("keynote", "poll", 5), ("keynote", "qa", 5)],
        )
        problems = validate_show(segs)
        self.assertEqual(len(problems), 2)

    def test_rejects_negative_start_and_non_positive_duration(self):
        problems = validate_show([Segment("intro", -5, 10), Segment("demo", 0, 0)])
        self.assertEqual(len(problems), 2)

    def test_reminders(self):
        self.assertEqual(reminder_times([Segment("demo", 10, 20)]), [("demo", 5)])


if __name__ == "__main__":
    unittest.main()
