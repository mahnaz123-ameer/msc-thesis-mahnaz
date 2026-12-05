import pytest
from grades import is_on_probation


def test_low_cgpa_on_probation():
    assert is_on_probation(1.5) is True


def test_just_below_threshold_on_probation():
    assert is_on_probation(1.99) is True


def test_at_threshold_not_on_probation():
    assert is_on_probation(2.0) is False


def test_high_cgpa_not_on_probation():
    assert is_on_probation(3.7) is False


def test_zero_cgpa_on_probation():
    assert is_on_probation(0.0) is True


def test_integer_cgpa():
    assert is_on_probation(1) is True
    assert is_on_probation(2) is False


@pytest.mark.parametrize("cgpa, expected", [(1.9, True), (2.0, False), (2.1, False)])
def test_boundaries(cgpa, expected):
    assert is_on_probation(cgpa) is expected


def test_negative_cgpa_on_probation():
    assert is_on_probation(-0.5) is True


def test_none_raises():
    with pytest.raises(TypeError):
        is_on_probation(None)


def test_string_raises():
    with pytest.raises(TypeError):
        is_on_probation("1.5")
