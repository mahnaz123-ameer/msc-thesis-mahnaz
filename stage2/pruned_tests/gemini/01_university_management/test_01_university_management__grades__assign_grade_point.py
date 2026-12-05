import math
import pytest

from grades import assign_grade_point


def test_failing_marks_below_forty():
    assert assign_grade_point(0) == 0.0
    assert assign_grade_point(0.0) == 0.0
    assert assign_grade_point(25) == 0.0
    assert assign_grade_point(39.9) == 0.0


def test_normal_passing_grade_points():
    assert assign_grade_point(42) == 2.0
    assert assign_grade_point(47.5) == 2.25
    assert assign_grade_point(52) == 2.5
    assert assign_grade_point(57.5) == 2.75
    assert assign_grade_point(62) == 3.0
    assert assign_grade_point(67.5) == 3.25
    assert assign_grade_point(72) == 3.5
    assert assign_grade_point(77.5) == 3.75
    assert assign_grade_point(90) == 4.0


def test_exact_boundary_thresholds():
    assert assign_grade_point(40) == 2.0
    assert assign_grade_point(45) == 2.25
    assert assign_grade_point(50) == 2.5
    assert assign_grade_point(55) == 2.75
    assert assign_grade_point(60) == 3.0
    assert assign_grade_point(65) == 3.25
    assert assign_grade_point(70) == 3.5
    assert assign_grade_point(75) == 3.75
    assert assign_grade_point(80) == 4.0
    assert assign_grade_point(100) == 4.0
    assert assign_grade_point(100.0) == 4.0


def test_out_of_range_marks_return_none():
    assert assign_grade_point(-0.01) is None
    assert assign_grade_point(-50) is None
    assert assign_grade_point(100.01) is None
    assert assign_grade_point(150) is None


def test_none_marks_returns_none():
    assert assign_grade_point(None) is None


def test_invalid_non_numeric_types_raise_type_error():
    with pytest.raises(TypeError):
        assign_grade_point("85")  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        assign_grade_point([80])  # type: ignore[arg-type]


def test_infinity_and_nan_inputs():
    assert assign_grade_point(math.inf) is None
    assert assign_grade_point(-math.inf) is None
    assert assign_grade_point(math.nan) == 0.0
