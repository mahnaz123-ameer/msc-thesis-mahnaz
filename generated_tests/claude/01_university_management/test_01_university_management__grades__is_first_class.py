import pytest
from grades import is_first_class


def test_high_cgpa_first_class():
    assert is_first_class(3.8) is True


def test_at_threshold_first_class():
    assert is_first_class(3.5) is True


def test_just_below_threshold_not_first_class():
    assert is_first_class(3.49) is False


def test_perfect_cgpa():
    assert is_first_class(4.0) is True


def test_zero_cgpa():
    assert is_first_class(0.0) is False


def test_integer_cgpa():
    assert is_first_class(4) is True
    assert is_first_class(3) is False


@pytest.mark.parametrize("cgpa, expected", [(3.4, False), (3.5, True), (3.6, True)])
def test_boundaries(cgpa, expected):
    assert is_first_class(cgpa) is expected


def test_negative_cgpa():
    assert is_first_class(-1.0) is False


def test_none_raises():
    with pytest.raises(TypeError):
        is_first_class(None)


def test_string_raises():
    with pytest.raises(TypeError):
        is_first_class("3.8")
