import pytest
from grades import calculate_marks_needed_to_pass


def test_normal_case():
    # 30 marks obtained out of 100 total, needing 40% to pass
    # Passing total = 40, needed = 40 - 30 = 10
    assert calculate_marks_needed_to_pass(30, 100, 40) == 10.0


def test_already_passed():
    # 50 marks obtained out of 100 total, needing 40% to pass
    # Passing total = 40, needed = 40 - 50 = -10 -> max(0, -10) = 0
    assert calculate_marks_needed_to_pass(50, 100, 40) == 0


def test_exact_passing_marks():
    # Exactly passing: 40 out of 100, 40% needed
    assert calculate_marks_needed_to_pass(40, 100, 40) == 0.0


def test_custom_passing_percent():
    # 25 marks obtained out of 100 total, needing 50% to pass
    # Passing total = 50, needed = 50 - 25 = 25
    assert calculate_marks_needed_to_pass(25, 100, 50) == 25.0


def test_rounding_case():
    # Total marks 150, 40% passing = 60
    # Current marks 20, needed = 60 - 20 = 40
    # Let's test a case that produces a fractional needed value
    # Total marks 100, 33.33% passing (or similar)
    # Passing total = 100 * (33.3 / 100) = 33.3
    # current_marks = 10 -> needed = 23.3
    assert calculate_marks_needed_to_pass(10, 100, 33.3) == 23.3


def test_floating_point_precision_rounding():
    # Test that rounding to 2 decimal places works correctly
    # 10 marks out of 300, 40% passing = 120 marks needed total
    # Needed = 120 - 10 = 110
    assert calculate_marks_needed_to_pass(10, 300, 40) == 110.0


def test_zero_total_marks():
    # Total marks 0, 40% passing = 0
    # Current marks 0 -> needed = 0
    assert calculate_marks_needed_to_pass(0, 0, 40) == 0.0


def test_zero_passing_percent():
    # 0% passing required
    assert calculate_marks_needed_to_pass(0, 100, 0) == 0.0


def test_100_percent_passing():
    # 100% passing required, total 100, current 50
    # Passing total = 100, needed = 100 - 50 = 50
    assert calculate_marks_needed_to_pass(50, 100, 100) == 50.0
