import pytest

from grades import assign_grade_point


def test_grade_point_for_100_marks():
    assert assign_grade_point(100) == 4.0


def test_grade_point_for_80_marks():
    assert assign_grade_point(80) == 4.0


def test_grade_point_for_75_marks():
    assert assign_grade_point(75) == 3.75


def test_grade_point_for_70_marks():
    assert assign_grade_point(70) == 3.5


def test_grade_point_for_65_marks():
    assert assign_grade_point(65) == 3.25


def test_grade_point_for_60_marks():
    assert assign_grade_point(60) == 3.0


def test_grade_point_for_55_marks():
    assert assign_grade_point(55) == 2.75


def test_grade_point_for_50_marks():
    assert assign_grade_point(50) == 2.5


def test_grade_point_for_45_marks():
    assert assign_grade_point(45) == 2.25


def test_grade_point_for_40_marks():
    assert assign_grade_point(40) == 2.0


def test_grade_point_below_40_marks():
    assert assign_grade_point(39) == 0.0


def test_grade_point_for_zero_marks():
    assert assign_grade_point(0) == 0.0


def test_grade_point_for_decimal_marks():
    assert assign_grade_point(82.5) == 4.0


def test_boundary_just_below_80():
    assert assign_grade_point(79.99) == 3.75


def test_boundary_just_below_75():
    assert assign_grade_point(74.99) == 3.5


def test_boundary_just_below_70():
    assert assign_grade_point(69.99) == 3.25


def test_boundary_just_below_65():
    assert assign_grade_point(64.99) == 3.0


def test_boundary_just_below_60():
    assert assign_grade_point(59.99) == 2.75


def test_boundary_just_below_55():
    assert assign_grade_point(54.99) == 2.5


def test_boundary_just_below_50():
    assert assign_grade_point(49.99) == 2.25


def test_boundary_just_below_45():
    assert assign_grade_point(44.99) == 2.0


def test_boundary_just_below_40():
    assert assign_grade_point(39.99) == 0.0


def test_none_marks():
    assert assign_grade_point(None) is None


@pytest.mark.parametrize("marks", [-1, -10, 100.01, 101, 150])
def test_marks_out_of_range(marks):
    assert assign_grade_point(marks) is None


@pytest.mark.parametrize("marks", ["50", "invalid", [], {}])
def test_invalid_marks_input_types(marks):
    with pytest.raises((TypeError, ValueError)):
        assign_grade_point(marks)


def test_integer_marks_input():
    assert assign_grade_point(85) == 4.0


def test_float_marks_input():
    assert assign_grade_point(67.5) == 3.25
