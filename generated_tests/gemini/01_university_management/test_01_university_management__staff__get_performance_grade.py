import pytest
from staff import get_performance_grade


def test_score_none():
    assert get_performance_grade(None) is None


@pytest.mark.parametrize(
    "score,expected",
    [
        (10, "Outstanding"),
        (9, "Outstanding"),
    ],
)
def test_score_outstanding(score, expected):
    assert get_performance_grade(score) == expected


@pytest.mark.parametrize(
    "score,expected",
    [
        (8.9, "Excellent"),
        (7, "Excellent"),
    ],
)
def test_score_excellent(score, expected):
    assert get_performance_grade(score) == expected


@pytest.mark.parametrize(
    "score,expected",
    [
        (6.9, "Good"),
        (5, "Good"),
    ],
)
def test_score_good(score, expected):
    assert get_performance_grade(score) == expected


@pytest.mark.parametrize(
    "score,expected",
    [
        (4.9, "Average"),
        (3, "Average"),
    ],
)
def test_score_average(score, expected):
    assert get_performance_grade(score) == expected


@pytest.mark.parametrize(
    "score,expected",
    [
        (2.9, "Poor"),
        (0, "Poor"),
        (-1, "Poor"),
    ],
)
def test_score_poor(score, expected):
    assert get_performance_grade(score) == expected
