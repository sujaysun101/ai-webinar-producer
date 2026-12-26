
"""Run of show reminder schedule."""
from dataclasses import dataclass
@dataclass
class Segment: name:str; start_min:int; duration_min:int
def validate_show(segments):
    problems=[]
    for i,s in enumerate(segments):
        if s.duration_min<=0: problems.append(f"{s.name}: duration must be positive")
        if i and s.start_min < segments[i-1].start_min+segments[i-1].duration_min: problems.append(f"{s.name}: overlaps previous segment")
    return problems
def reminder_times(segments, lead_min=5):
    return [(s.name, s.start_min-lead_min) for s in segments if s.start_min-lead_min>=0]
