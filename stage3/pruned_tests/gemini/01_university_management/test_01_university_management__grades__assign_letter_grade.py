import math
import pytest

from grades import assign_letter_grade


def test_failing_grade_below_forty():
    assert assign_letter_grade(0) == "F"
    assert assign_letter_grade(0.0) == "F"
    assert assign_letter_grade(20) == "F"
    assert assign_letter_grade(39.9) == "F"


def test_normal_passing_letter_grades():
    assert assign_letter_grade(42) == "D"
    assert assign_letter_grade(47.5) == "C"
    assert assign_letter_grade(52) == "C+"
    assert assign_letter_grade(57.5) == "B-"
    assert assign_letter_grade(62) == "B"
    assert assign_letter_grade(67.5) == "B+"
    assert assign_letter_grade(72) == "A-"
    assert assign_letter_grade(77.5) == "A"
    assert assign_letter_grade(92) == "A+"


def test_exact_boundary_thresholds():
    assert assign_letter_grade(40) == "D"
    assert assign_letter_grade(45) == "C"
    assert assign_letter_grade(50) == "C+"
    assert assign_letter_grade(55) == "B-"
    assert assign_letter_grade(60) == "B"
    assert assign_letter_grade(65) == "B+"
    assert assign_letter_grade(70) == "A-"
    assert assign_letter_grade(75) == "A"
    assert assign_letter_grade(80) == "A+"
    assert assign_letter_grade(100) == "A+"
    assert assign_letter_grade(100.0) == "A+"


def test_out_of_range_marks_return_none():
    assert assign_letter_grade(-0.01) is None
    assert assign_letter_grade(-25) is None
    assert assign_letter_grade(100.01) is None
    assert assign_letter_grade(120) is None


def test_none_marks_returns_none():
    assert assign_letter_grade(None) is None


def test_invalid_non_numeric_types_raise_type_error():
    with pytest.raises(TypeError):
        assign_letter_grade("90")  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        assign_letter_grade({"marks": 80})  # type: ignore[arg-type]


def test_infinity_and_nan_inputs():
    assert assign_letter_grade(math.inf) is None
    assert assign_letter_grade(-math.inf) is None
    assert assign_letter_grade(math.nan) == "F"
