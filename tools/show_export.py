"""Formula-safe CSV and JSON exporters for webinar run-of-show plans and reminders."""
from __future__ import annotations

import csv
import io
import json
from datetime import datetime

from tools.show import reminders, validate


def csv_cell(value: object) -> str:
    """Neutralize spreadsheet formula triggers before CSV output."""
    text = "" if value is None else str(value)
    if text and text[0] in ("=", "+", "-", "@", "\t", "\r"):
        return "'" + text
    return text


def export_run_of_show_csv(segments: list[dict], total_minutes: int) -> str:
    """Validate and export a run-of-show schedule with cumulative start offsets."""
    errors = validate(segments, total_minutes)
    if errors:
        raise ValueError("; ".join(errors))
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(["order", "start_min", "minutes", "name", "owner"])
    cursor = 0
    for idx, seg in enumerate(segments, start=1):
        writer.writerow([
            idx,
            cursor,
            seg["minutes"],
            csv_cell(seg["name"]),
            csv_cell(seg["owner"]),
        ])
        cursor += seg["minutes"]
    return buf.getvalue()


def export_run_of_show_json(segments: list[dict], total_minutes: int, start: datetime) -> str:
    """Export validated run-of-show segments and ISO8601 reminder timestamps."""
    errors = validate(segments, total_minutes)
    if errors:
        raise ValueError("; ".join(errors))
    schedule = reminders(start)
    payload = {
        "total_minutes": total_minutes,
        "scheduled_minutes": sum(s["minutes"] for s in segments),
        "segments": segments,
        "reminders": {k: v.isoformat() for k, v in schedule.items()},
    }
    return json.dumps(payload, indent=2, sort_keys=True)
