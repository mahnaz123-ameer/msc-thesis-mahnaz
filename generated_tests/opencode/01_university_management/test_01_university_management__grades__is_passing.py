import pytest

from grades import is_passing


def test_marks_above_threshold_are_passing():
    assert is_passing(41) is True


def test_marks_at_threshold_are_passing():
    assert is_passing(40) is True


def test_marks_below_threshold_are_not_passing():
    assert is_passing(39) is False


def test_zero_marks_are_not_passing():
    assert is_passing(0) is False


def test_negative_marks_are_not_passing():
    assert is_passing(-10) is False


def test_maximum_marks_are_passing():
    assert is_passing(100) is True


def test_float_at_threshold_is_passing():
    assert is_passing(40.0) is True


def test_float_above_threshold_is_passing():
    assert is_passing(75.5) is True


def test_float_below_threshold_is_not_passing():
    assert is_passing(39.99) is False


def test_none_is_not_passing():
    assert is_passing(None) is False


def test_boolean_true_is_not_passing():
    assert is_passing(True) is False


def test_boolean_false_is_not_passing():
    assert is_passing(False) is False


@pytest.mark.parametrize(
    "invalid_marks",
    [
        "40",
        "passing",
        [40],
        {"marks": 40},
        object(),
    ],
)
def test_non_numeric_inputs_raise_type_error(invalid_marks):
    with pytest.raises(TypeError):
        is_passing(invalid_marks)
