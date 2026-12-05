from grades import calculate_weighted_average
import pytest

def test_normal_case():
    # 30% of 80 (24) + 70% of 70 (49) = 73.0
    assessments = [(80, 30), (70, 70)]
    assert calculate_weighted_average(assessments) == 73.0

def test_multiple_assessments():
    # 20% of 90 (18) + 30% of 80 (24) + 50% of 70 (35) = 77.0
    assessments = [(90, 20), (80, 30), (70, 50)]
    assert calculate_weighted_average(assessments) == 77.0

def test_rounding_case():
    # 33% of 85 (28.05) + 67% of 90 (60.3) = 88.35
    assessments = [(85, 33), (90, 67)]
    assert calculate_weighted_average(assessments) == 88.35

def test_empty_assessments():
    assert calculate_weighted_average([]) == 0.0

def test_invalid_total_weight_less_than_100():
    assessments = [(80, 30), (70, 60)]  # Total weight = 90
    assert calculate_weighted_average(assessments) is None

def test_invalid_total_weight_greater_than_100():
    assessments = [(80, 40), (70, 70)]  # Total weight = 110
    assert calculate_weighted_average(assessments) is None

def test_zero_weight_assessments_invalid():
    assessments = [(80, 0), (70, 0)]  # Total weight = 0
    assert calculate_weighted_average(assessments) is None
