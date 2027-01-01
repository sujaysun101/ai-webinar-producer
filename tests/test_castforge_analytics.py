import unittest

from api.analytics import compute_engagement_summary, export_run_of_show_csv, render_markdown_run_sheet


class TestCastForgeAnalytics(unittest.TestCase):
    def test_engagement_summary_bounds_and_score(self) -> None:
        s = compute_engagement_summary(attendees_joined=100, attendees_stayed=80, questions_total=20, polls_answered=40)
        self.assertEqual(s.retention_pct, 80.0)
        self.assertEqual(s.engagement_score, 60.0)
        with self.assertRaises(ValueError):
            compute_engagement_summary(0, 0, 0, 0)
        with self.assertRaises(ValueError):
            compute_engagement_summary(10, 11, 0, 0)

    def test_csv_export_neutralizes_formulas(self) -> None:
        out = export_run_of_show_csv([
            {"title": "=cmd|'/C calc'!A0", "speaker": "+Host", "start_min": 0, "end_min": 10},
        ])
        self.assertIn("'=cmd|", out)
        self.assertIn("'+Host", out)

    def test_markdown_run_sheet(self) -> None:
        md = render_markdown_run_sheet("Q1 Launch", [
            {"title": "Q&A", "speaker": "Alex", "start_min": 20, "end_min": 35},
            {"title": "Intro", "speaker": "Sam", "start_min": 0, "end_min": 20},
        ])
        self.assertLess(md.index("Intro"), md.index("Q&A"))


if __name__ == "__main__":
    unittest.main()
