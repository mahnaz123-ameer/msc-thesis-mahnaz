import pytest
from safety import calculate_safety_score


def test_normal_case_perfect_score():
    """Test when there are no SOS calls or deviations, should return 100."""
    assert calculate_safety_score(0, 0, 10) == 100.0


def test_normal_case_mixed_issues():
    """Test a typical scenario with some SOS calls and deviations."""
    # sos_rate = 1 / 10 = 0.1 -> penalty = 0.1 * 50 * 100 = 500? Wait, let's check formula:
    # score = 100 - (0.1 * 5000) - (2/10 * 3000) = 100 - 500 - 600 = -1000 -> clamped to 0.
    # Let's use smaller fractions: 
    # sos_count = 0, deviation_count = 1, total_rides = 100
    # deviation_rate = 1 / 100 = 0.01
    # penalty = 0.01 * 30 * 100 = 30
    # score = 100 - 30 = 70
    assert calculate_safety_score(0, 1, 100) == 70.0


def test_normal_case_sos_penalty():
    """Test score calculation specifically with SOS counts."""
    # sos_count = 1, total_rides = 100 -> sos_rate = 0.01
    # penalty = 0.01 * 50 * 100 = 50
    # score = 100 - 50 = 50
    assert calculate_safety_score(1, 0, 100) == 50.0


def test_edge_case_zero_total_rides():
    """Test when total rides is zero, should return 100 (avoiding division by zero)."""
    assert calculate_safety_score(0, 0, 0) == 100.0


def test_edge_case_negative_total_rides():
    """Test when total rides is negative, should return 100."""
    assert calculate_safety_score(1, 1, -5) == 100.0


def test_edge_case_score_below_zero():
    """Test when penalties are extremely high, score should be clamped at 0."""
    assert calculate_safety_score(10, 10, 1) == 0.0


def test_edge_case_floating_point_rounding():
    """Test that the output is properly rounded to 2 decimal places."""
    # sos_count = 1, deviation_count = 1, total_rides = 300
    # sos_rate = 1/300
    # deviation_rate = 1/300
    # score = 100 - (1/300 * 5000) - (1/300 * 3000)
    # = 100 - 5000/300 - 3000/300
    # = 100 - 16.666... - 10 = 73.333...
    assert calculate_safety_score(1, 1, 300) == 73.33
