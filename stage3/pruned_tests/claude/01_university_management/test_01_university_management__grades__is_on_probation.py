import pytest
from grades import is_on_probation


def test_low_cgpa_on_probation():
    assert is_on_probation(1.5) is True




def test_at_threshold_not_on_probation():
    assert is_on_probation(2.0) is False






def test_integer_cgpa():
    assert is_on_probation(1) is True
    assert is_on_probation(2) is False


@pytest.mark.parametrize("cgpa, expected", [  (2.1, False)])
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
