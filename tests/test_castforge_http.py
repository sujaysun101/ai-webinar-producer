import unittest

from api.main import handle_schedule_payload, render_prometheus_metrics, render_studio_html


class TestCastForgeHttpServer(unittest.TestCase):
    def test_schedule_handler_valid_and_overlap(self) -> None:
        code, body = handle_schedule_payload({
            "segments": [
                {"title": "Open", "start_min": 0, "end_min": 10},
                {"title": "Demo", "start_min": 10, "end_min": 25},
            ]
        })
        self.assertEqual(code, 200)
        self.assertTrue(body["valid"])
        self.assertEqual(body["total_duration_min"], 25)

        code2, body2 = handle_schedule_payload({
            "segments": [
                {"title": "A", "start_min": 0, "end_min": 15},
                {"title": "B", "start_min": 10, "end_min": 20},
            ]
        })
        self.assertEqual(code2, 200)
        self.assertFalse(body2["valid"])

    def test_schedule_handler_rejects_bad_types(self) -> None:
        self.assertEqual(handle_schedule_payload({"segments": "not-a-list"})[0], 400)
        self.assertEqual(handle_schedule_payload({"segments": [{"title": "", "start_min": 0, "end_min": 5}]})[0], 422)

    def test_metrics_and_studio_html_render(self) -> None:
        self.assertIn("castforge_schedules_validated_total", render_prometheus_metrics())
        self.assertIn("CastForge", render_studio_html())


if __name__ == "__main__":
    unittest.main()
