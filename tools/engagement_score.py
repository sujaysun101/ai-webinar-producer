"""Webinar engagement score from poll/chat stats."""
from dataclasses import dataclass

@dataclass
class WebinarStats:
    registered: int
    attended: int
    poll_responses: int
    chat_messages: int
    questions: int
    avg_watch_minutes: float
    scheduled_minutes: float

def _rate(n, d):
    return n / d if d else 0.0

def engagement_score(s):
    if s.scheduled_minutes <= 0:
        raise ValueError("scheduled_minutes must be > 0")
    attendance = _rate(s.attended, s.registered)
    polls = _rate(s.poll_responses, s.attended)
    chat = min(_rate(s.chat_messages, s.attended) / 3.0, 1.0)
    qa = min(_rate(s.questions, s.attended) / 0.5, 1.0)
    watch = min(s.avg_watch_minutes / s.scheduled_minutes, 1.0)
    score = 100 * (0.30 * attendance + 0.20 * polls + 0.20 * chat + 0.10 * qa + 0.20 * watch)
    return round(score, 2)

def grade(score):
    return "excellent" if score >= 75 else "good" if score >= 50 else "fair" if score >= 25 else "low"

def weakest_component(s):
    comps = {"attendance": _rate(s.attended, s.registered),
             "polls": _rate(s.poll_responses, s.attended),
             "watch_time": min(s.avg_watch_minutes / s.scheduled_minutes, 1.0) if s.scheduled_minutes else 0.0}
    return min(comps, key=lambda k: comps[k])
