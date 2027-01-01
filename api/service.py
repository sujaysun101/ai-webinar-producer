"""CastForge (formerly ai-webinar-producer) non-TS Python run-of-show API helpers."""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class ScheduleValidationResult:
    valid: bool
    segment_count: int
    total_duration_min: int
    overlaps: list[tuple[str, str]]


def validate_run_of_show(segments: list[dict[str, Any]]) -> ScheduleValidationResult:
    """Validate webinar run-of-show segments: non-empty titles, positive durations, overlap detection."""
    if not segments or len(segments) > 200:
        raise ValueError("segments must contain between 1 and 200 entries")

    normalized: list[tuple[int, int, str]] = []
    for i, seg in enumerate(segments):
        title = str(seg.get("title", "")).strip()
        if not title:
            raise ValueError(f"segment[{i}]: title must be non-empty")
        start = seg.get("start_min")
        end = seg.get("end_min")
        if not isinstance(start, int) or isinstance(start, bool) or not isinstance(end, int) or isinstance(end, bool):
            raise ValueError(f"segment[{i}]: start_min and end_min must be integers")
        if start < 0 or end <= start:
            raise ValueError(f"segment[{i}]: invalid interval [{start}, {end}]")
        normalized.append((start, end, title))

    normalized.sort(key=lambda item: (item[0], item[1]))
    overlaps: list[tuple[str, str]] = []
    for i in range(len(normalized) - 1):
        _, prev_end, prev_title = normalized[i]
        next_start, _, next_title = normalized[i + 1]
        if next_start < prev_end:
            overlaps.append((prev_title, next_title))

    total = max(item[1] for item in normalized) - min(item[0] for item in normalized)
    return ScheduleValidationResult(
        valid=len(overlaps) == 0,
        segment_count=len(normalized),
        total_duration_min=total,
        overlaps=overlaps,
    )


def is_ready() -> tuple[bool, str]:
    key = os.environ.get("CASTFORGE_JWT_SECRET", "").strip()
    if len(key) < 32:
        return False, "CASTFORGE_JWT_SECRET must be at least 32 characters"
    return True, "ready"
