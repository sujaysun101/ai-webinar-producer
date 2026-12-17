"""Run of show validation and reminder schedule for a webinar producer."""
from datetime import datetime,timedelta
def validate(segments,total_minutes):
    errors=[]; t=0
    for s in segments:
        if s["minutes"]<=0: errors.append(f"{s['name']}: minutes must be positive")
        if not s.get("owner"): errors.append(f"{s['name']}: no owner")
        t+=s["minutes"]
    if t>total_minutes: errors.append(f"segments total {t} over budget {total_minutes}")
    if not any(s["name"].lower().startswith("q") for s in segments): errors.append("no Q and A segment")
    return errors
def reminders(start):
    return {"7d":start-timedelta(days=7),"1d":start-timedelta(days=1),
            "1h":start-timedelta(hours=1),"10m":start-timedelta(minutes=10)}
def dropoff(joined,peak,finished):
    if joined<=0: return 0.0
    return round(1-finished/joined,3)
