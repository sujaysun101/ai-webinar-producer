"""Run of show schedule validation and reminder schedule."""
from dataclasses import dataclass


@dataclass
class Segment:
    name: str
    start_min: int
    duration_min: int


def find_overlaps(segments):
    """Return list of (first_name, second_name, overlap_min) for all overlapping segments."""
    overlaps = []
    ordered = sorted(segments, key=lambda s: (s.start_min, s.name))
    for i, cur in enumerate(ordered):
        if cur.duration_min <= 0:
            continue
        cur_end = cur.start_min + cur.duration_min
        for nxt in ordered[i + 1:]:
            if nxt.start_min >= cur_end:
                break
            if nxt.duration_min <= 0:
                continue
            nxt_end = nxt.start_min + nxt.duration_min
            overlap = min(cur_end, nxt_end) - nxt.start_min
            if overlap > 0:
                overlaps.append((cur.name, nxt.name, overlap))
    return overlaps


def validate_show(segments):
    problems = []
    for s in segments:
        if s.start_min < 0:
            problems.append(f"{s.name}: start_min must be non-negative")
        if s.duration_min <= 0:
            problems.append(f"{s.name}: duration must be positive")
    for first, second, overlap in find_overlaps(segments):
        problems.append(f"{second}: overlaps {first} by {overlap} min")
    return problems


def reminder_times(segments, lead_min=5):
    return [(s.name, s.start_min - lead_min) for s in segments if s.start_min - lead_min >= 0]
