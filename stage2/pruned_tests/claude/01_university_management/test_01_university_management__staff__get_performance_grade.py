import pytest
from staff import get_performance_grade


@pytest.mark.parametrize("score, expected", [
    (10, "Outstanding"),
    (9.5, "Outstanding"),
    (8, "Excellent"),
    (6, "Good"),
    (4, "Average"),
    (1, "Poor"),
])
def test_typical_scores(score, expected):
    assert get_performance_grade(score) == expected


@pytest.mark.parametrize("score, expected", [
    (9, "Outstanding"),
    (8.99, "Excellent"),
    (7, "Excellent"),
    (6.99, "Good"),
    (5, "Good"),
    (4.99, "Average"),
    (3, "Average"),
    (2.99, "Poor"),
])
def test_boundaries(score, expected):
    assert get_performance_grade(score) == expected


def test_zero_is_poor():
    assert get_performance_grade(0) == "Poor"


def test_negative_score_is_poor():
    assert get_performance_grade(-5) == "Poor"


def test_very_high_score_is_outstanding():
    assert get_performance_grade(1000) == "Outstanding"


def test_none_returns_none():
    assert get_performance_grade(None) is None


def test_string_score_raises_type_error():
    with pytest.raises(TypeError):
        get_performance_grade("9")


def test_list_score_raises_type_error():
    with pytest.raises(TypeError):
        get_performance_grade([9])
