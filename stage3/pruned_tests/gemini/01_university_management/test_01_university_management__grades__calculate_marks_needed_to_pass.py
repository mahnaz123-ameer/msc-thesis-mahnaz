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




def test_rounding_case():
    # Total marks 150, 40% passing = 60
    # Current marks 20, needed = 60 - 20 = 40
    # Let's test a case that produces a fractional needed value
    # Total marks 100, 33.33% passing (or similar)
    # Passing total = 100 * (33.3 / 100) = 33.3
    # current_marks = 10 -> needed = 23.3
    assert calculate_marks_needed_to_pass(10, 100, 33.3) == 23.3








