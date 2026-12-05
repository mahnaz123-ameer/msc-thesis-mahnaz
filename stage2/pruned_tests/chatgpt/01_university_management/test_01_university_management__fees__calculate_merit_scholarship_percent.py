import pytest

from fees import calculate_merit_scholarship_percent


def test_full_scholarship_for_highest_cgpa():
    assert calculate_merit_scholarship_percent(4.0) == 100


def test_full_scholarship_at_3_75():
    assert calculate_merit_scholarship_percent(3.75) == 100


def test_75_percent_scholarship():
    assert calculate_merit_scholarship_percent(3.5) == 75


def test_50_percent_scholarship():
    assert calculate_merit_scholarship_percent(3.25) == 50


def test_25_percent_scholarship():
    assert calculate_merit_scholarship_percent(3.0) == 25


def test_zero_scholarship_below_3_0():
    assert calculate_merit_scholarship_percent(2.99) == 0


def test_zero_scholarship_for_zero_cgpa():
    assert calculate_merit_scholarship_percent(0.0) == 0


def test_boundary_just_below_3_75():
    assert calculate_merit_scholarship_percent(3.749) == 75


def test_boundary_just_below_3_5():
    assert calculate_merit_scholarship_percent(3.499) == 50


def test_boundary_just_below_3_25():
    assert calculate_merit_scholarship_percent(3.249) == 25


def test_boundary_just_below_3_0():
    assert calculate_merit_scholarship_percent(2.999) == 0


@pytest.mark.parametrize("cgpa", [-0.1, -1.0, 4.01, 4.5, 5.0])
def test_invalid_cgpa_out_of_range(cgpa):
    assert calculate_merit_scholarship_percent(cgpa) is None


@pytest.mark.parametrize("cgpa", [None, "3.5", "invalid", [], {}])
def test_invalid_cgpa_input_types(cgpa):
    with pytest.raises((TypeError, ValueError)):
        calculate_merit_scholarship_percent(cgpa)


def test_integer_cgpa_input():
    assert calculate_merit_scholarship_percent(3) == 25


def test_float_cgpa_input():
    assert calculate_merit_scholarship_percent(3.8) == 100
