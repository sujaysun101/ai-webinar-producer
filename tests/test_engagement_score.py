import sys; sys.path.insert(0, "tools")
import pytest
from engagement_score import WebinarStats, engagement_score, grade, weakest_component

FULL = WebinarStats(100, 100, 100, 300, 50, 60, 60)
EMPTY = WebinarStats(100, 0, 0, 0, 0, 0, 60)

def test_score_bounds():
    assert engagement_score(FULL) == 100.0
    assert engagement_score(EMPTY) == 0.0

def test_partial_score_and_grade():
    s = WebinarStats(200, 100, 50, 150, 25, 30, 60)
    assert engagement_score(s) == 50.0
    assert grade(50.0) == "good" and grade(80) == "excellent" and grade(10) == "low"

def test_weakest_and_validation():
    assert weakest_component(EMPTY) == "attendance"
    with pytest.raises(ValueError):
        engagement_score(WebinarStats(1, 1, 0, 0, 0, 0, 0))
