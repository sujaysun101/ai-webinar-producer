"""CastForge (formerly ai-webinar-producer) webinar engagement analytics & safe exports."""

from __future__ import annotations

import csv
import io
from dataclasses import dataclass
from typing import Any


def _csv_cell(value: Any) -> str:
    text = str(value if value is not None else "")
    if text and text[0] in ("=", "+", "-", "@", "\t", "\r"):
        return "'" + text
    return text


@dataclass(frozen=True)
class EngagementSummary:
    attendees_total: int
    questions_total: int
    polls_answered: int
    retention_pct: float
    engagement_score: float


def compute_engagement_summary(
    attendees_joined: int,
    attendees_stayed: int,
    questions_total: int,
    polls_answered: int,
) -> EngagementSummary:
    """Compute bounded webinar retention and engagement metrics."""
    if attendees_joined <= 0:
        raise ValueError("attendees_joined must be positive")
    if attendees_stayed < 0 or attendees_stayed > attendees_joined:
        raise ValueError("attendees_stayed must be between 0 and attendees_joined")
    if questions_total < 0 or polls_answered < 0:
        raise ValueError("questions_total and polls_answered must be non-negative")

    retention = round((attendees_stayed / attendees_joined) * 100.0, 2)
    interaction_rate = min(100.0, ((questions_total + polls_answered) / attendees_joined) * 50.0)
    score = round(0.6 * retention + 0.4 * interaction_rate, 2)
    return EngagementSummary(
        attendees_total=attendees_joined,
        questions_total=questions_total,
        polls_answered=polls_answered,
        retention_pct=retention,
        engagement_score=score,
    )


def export_run_of_show_csv(segments: list[dict[str, Any]]) -> str:
    """Export webinar run-of-show cues as formula-safe CSV."""
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["title", "speaker", "start_min", "end_min", "duration_min"])
    for seg in segments:
        start = int(seg["start_min"])
        end = int(seg["end_min"])
        if start < 0 or end <= start:
            raise ValueError(f"invalid segment interval [{start}, {end}]")
        writer.writerow([
            _csv_cell(seg.get("title", "")),
            _csv_cell(seg.get("speaker", "")),
            start,
            end,
            end - start,
        ])
    return buf.getvalue()


def render_markdown_run_sheet(webinar_title: str, segments: list[dict[str, Any]]) -> str:
    """Render a clean producer run-sheet table in Markdown."""
    lines = [
        f"# {webinar_title.strip() or 'Webinar Run Sheet'}",
        "",
        "| Start | End | Duration | Segment | Speaker |",
        "|---:|---:|---:|---|---|",
    ]
    for seg in sorted(segments, key=lambda s: (int(s["start_min"]), int(s["end_min"]))):
        s, e = int(seg["start_min"]), int(seg["end_min"])
        lines.append(f"| {s}m | {e}m | {e - s}m | {seg.get('title','')} | {seg.get('speaker','')} |")
    return "\n".join(lines) + "\n"
