import os
import unittest

from api.service import is_ready, validate_run_of_show


class TestCastForgeApi(unittest.TestCase):
    def test_valid_schedule_passes_without_overlaps(self) -> None:
        res = validate_run_of_show([
            {"title": "Intro", "start_min": 0, "end_min": 5},
            {"title": "Demo", "start_min": 5, "end_min": 25},
            {"title": "Q&A", "start_min": 25, "end_min": 40},
        ])
        self.assertTrue(res.valid)
        self.assertEqual(res.segment_count, 3)
        self.assertEqual(res.total_duration_min, 40)
        self.assertEqual(res.overlaps, [])

    def test_detects_overlapping_segments(self) -> None:
        res = validate_run_of_show([
            {"title": "Keynote", "start_min": 0, "end_min": 20},
            {"title": "Panel", "start_min": 15, "end_min": 35},
        ])
        self.assertFalse(res.valid)
        self.assertEqual(res.overlaps, [("Keynote", "Panel")])

    def test_rejects_bad_intervals_and_blank_title(self) -> None:
        with self.assertRaises(ValueError):
            validate_run_of_show([{"title": " ", "start_min": 0, "end_min": 10}])
        with self.assertRaises(ValueError):
            validate_run_of_show([{"title": "Bad", "start_min": 10, "end_min": 5}])

    def test_readiness_fails_closed(self) -> None:
        old = os.environ.pop("CASTFORGE_JWT_SECRET", None)
        try:
            ok, _ = is_ready()
            self.assertFalse(ok)
            os.environ["CASTFORGE_JWT_SECRET"] = "c" * 32
            self.assertTrue(is_ready()[0])
        finally:
            if old is None:
                os.environ.pop("CASTFORGE_JWT_SECRET", None)
            else:
                os.environ["CASTFORGE_JWT_SECRET"] = old


if __name__ == "__main__":
    unittest.main()
