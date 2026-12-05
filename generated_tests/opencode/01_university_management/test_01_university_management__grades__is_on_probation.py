import pytest

from grades import is_on_probation


def test_cgpa_below_threshold_is_on_probation():
    assert is_on_probation(1.5) is True


def test_cgpa_well_below_threshold_is_on_probation():
    assert is_on_probation(0.5) is True


def test_cgpa_at_threshold_is_not_on_probation():
    assert is_on_probation(2.0) is False


def test_cgpa_above_threshold_is_not_on_probation():
    assert is_on_probation(2.5) is False


def test_high_cgpa_is_not_on_probation():
    assert is_on_probation(4.0) is False


def test_zero_cgpa_is_on_probation():
    assert is_on_probation(0) is True


def test_negative_cgpa_is_on_probation():
    assert is_on_probation(-1.0) is True


def test_just_below_threshold_is_on_probation():
    assert is_on_probation(1.9999999999) is True


def test_just_above_threshold_is_not_on_probation():
    assert is_on_probation(2.0000000001) is False


def test_negative_infinity_is_on_probation():
    assert is_on_probation(float("-inf")) is True


def test_positive_infinity_is_not_on_probation():
    assert is_on_probation(float("inf")) is False


def test_nan_is_not_on_probation():
    assert is_on_probation(float("nan")) is False


def test_none_input_raises_type_error():
    with pytest.raises(TypeError):
        is_on_probation(None)


def test_string_input_raises_type_error():
    with pytest.raises(TypeError):
        is_on_probation("1.5")


def test_list_input_raises_type_error():
    with pytest.raises(TypeError):
        is_on_probation([1.5])


def test_dict_input_raises_type_error():
    with pytest.raises(TypeError):
        is_on_probation({"cgpa": 1.5})


def test_complex_input_raises_type_error():
    with pytest.raises(TypeError):
        is_on_probation(1.5 + 0j)
