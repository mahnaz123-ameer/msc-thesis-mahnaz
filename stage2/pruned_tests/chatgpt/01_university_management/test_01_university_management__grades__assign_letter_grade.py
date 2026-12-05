import pytest

from grades import assign_letter_grade


def test_grade_a_plus():
    assert assign_letter_grade(80) == "A+"


def test_grade_a_plus_for_100_marks():
    assert assign_letter_grade(100) == "A+"


def test_grade_a():
    assert assign_letter_grade(75) == "A"


def test_grade_a_minus():
    assert assign_letter_grade(70) == "A-"


def test_grade_b_plus():
    assert assign_letter_grade(65) == "B+"


def test_grade_b():
    assert assign_letter_grade(60) == "B"


def test_grade_b_minus():
    assert assign_letter_grade(55) == "B-"


def test_grade_c_plus():
    assert assign_letter_grade(50) == "C+"


def test_grade_c():
    assert assign_letter_grade(45) == "C"


def test_grade_d():
    assert assign_letter_grade(40) == "D"


def test_grade_f():
    assert assign_letter_grade(39) == "F"


def test_grade_f_for_zero_marks():
    assert assign_letter_grade(0) == "F"


def test_grade_with_decimal_marks():
    assert assign_letter_grade(82.5) == "A+"


def test_boundary_just_below_80():
    assert assign_letter_grade(79.99) == "A"


def test_boundary_just_below_75():
    assert assign_letter_grade(74.99) == "A-"


def test_boundary_just_below_70():
    assert assign_letter_grade(69.99) == "B+"


def test_boundary_just_below_65():
    assert assign_letter_grade(64.99) == "B"


def test_boundary_just_below_60():
    assert assign_letter_grade(59.99) == "B-"


def test_boundary_just_below_55():
    assert assign_letter_grade(54.99) == "C+"


def test_boundary_just_below_50():
    assert assign_letter_grade(49.99) == "C"


def test_boundary_just_below_45():
    assert assign_letter_grade(44.99) == "D"


def test_boundary_just_below_40():
    assert assign_letter_grade(39.99) == "F"


def test_none_marks():
    assert assign_letter_grade(None) is None


@pytest.mark.parametrize("marks", [-1, -10, 100.01, 101, 150])
def test_marks_out_of_range(marks):
    assert assign_letter_grade(marks) is None


@pytest.mark.parametrize("marks", ["50", "invalid", [], {}])
def test_invalid_marks_input_types(marks):
    with pytest.raises((TypeError, ValueError)):
        assign_letter_grade(marks)


def test_integer_marks_input():
    assert assign_letter_grade(85) == "A+"


def test_float_marks_input():
    assert assign_letter_grade(67.5) == "B+"


def test_boolean_marks_input():
    assert assign_letter_grade(True) == "F"
