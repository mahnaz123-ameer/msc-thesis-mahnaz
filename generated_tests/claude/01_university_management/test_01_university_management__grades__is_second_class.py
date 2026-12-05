import pytest
from grades import is_second_class


def test_mid_range_second_class():
    assert is_second_class(3.2) is True


def test_lower_bound_inclusive():
    assert is_second_class(3.0) is True


def test_just_below_lower_bound():
    assert is_second_class(2.99) is False


def test_just_below_upper_bound():
    assert is_second_class(3.49) is True


def test_upper_bound_exclusive():
    assert is_second_class(3.5) is False


def test_first_class_cgpa_not_second_class():
    assert is_second_class(3.9) is False


def test_low_cgpa_not_second_class():
    assert is_second_class(2.0) is False


def test_zero_cgpa():
    assert is_second_class(0) is False


def test_integer_three():
    assert is_second_class(3) is True


@pytest.mark.parametrize(
    "cgpa, expected",
    [(2.9, False), (3.0, True), (3.25, True), (3.5, False), (4.0, False)],
)
def test_boundaries(cgpa, expected):
    assert is_second_class(cgpa) is expected


def test_none_raises():
    with pytest.raises(TypeError):
        is_second_class(None)


def test_string_raises():
    with pytest.raises(TypeError):
        is_second_class("3.2")
