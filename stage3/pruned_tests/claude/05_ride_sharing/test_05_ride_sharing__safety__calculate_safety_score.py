import pytest
from safety import calculate_safety_score


def test_perfect_record_scores_100():
    assert calculate_safety_score(0, 0, 50) == 100






def test_sos_and_deviation_combined():
    assert calculate_safety_score(1, 1, 200) == 60






def test_rounding_non_trivial():
    assert calculate_safety_score(1, 0, 3000) == 98.33


def test_score_clamped_at_zero():
    assert calculate_safety_score(10, 10, 100) == 0




def test_score_clamped_at_100_for_negative_counts():
    assert calculate_safety_score(-1, 0, 100) == 100


def test_zero_rides_returns_100():
    assert calculate_safety_score(5, 5, 0) == 100


def test_negative_rides_returns_100():
    assert calculate_safety_score(1, 1, -10) == 100


def test_score_within_bounds():
    for sos, dev, rides in [(0, 0, 1), (1, 1, 1), (3, 7, 500), (0, 50, 100)]:
        score = calculate_safety_score(sos, dev, rides)
        assert 0 <= score <= 100


def test_none_total_rides_raises_type_error():
    with pytest.raises(TypeError):
        calculate_safety_score(0, 0, None)


def test_none_sos_count_raises_type_error():
    with pytest.raises(TypeError):
        calculate_safety_score(None, 0, 10)


def test_string_deviation_count_raises_type_error():
    with pytest.raises(TypeError):
        calculate_safety_score(0, "1", 10)
