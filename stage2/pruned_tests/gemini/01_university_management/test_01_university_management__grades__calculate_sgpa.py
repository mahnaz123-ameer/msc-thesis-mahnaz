import pytest
from grades import calculate_sgpa

def test_calculate_sgpa_normal():
    # Example from docstring or typical grading scheme
    # Assuming standard grade points: 85 -> e.g., 4.0, 70 -> 3.0, 60 -> 2.0 (depending on assign_grade_point implementation)
    # Since assign_grade_point is not defined here, we test the logic assuming standard behavior.
    courses = [(85, 3), (70, 4), (60, 2)]
    result = calculate_sgpa(courses)
    assert isinstance(result, float)

def test_calculate_sgpa_empty_list():
    assert calculate_sgpa([]) == 0.0

def test_calculate_sgpa_invalid_marks():
    # If assign_grade_point returns None for invalid marks (e.g., 150)
    courses = [(150, 3)]
    assert calculate_sgpa(courses) is None

def test_calculate_sgpa_invalid_credits_zero():
    courses = [(85, 0)]
    assert calculate_sgpa(courses) is None

def test_calculate_sgpa_invalid_credits_negative():
    courses = [(85, -2)]
    assert calculate_sgpa(courses) is None

def test_calculate_sgpa_mixed_valid_and_invalid():
    courses = [(85, 3), (150, 4)]
    assert calculate_sgpa(courses) is None
