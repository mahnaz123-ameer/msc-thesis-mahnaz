import pytest
from arrow.util import is_timestamp


@pytest.mark.parametrize("value", [0,  -1,  1565358758.123,  -3.5])
def test_numeric_values_are_timestamps(value):
    assert is_timestamp(value) is True


@pytest.mark.parametrize("value", ["1565358758",     ])
def test_numeric_strings_are_timestamps(value):
    assert is_timestamp(value) is True


@pytest.mark.parametrize("value", ["",    ])
def test_non_numeric_strings(value):
    assert is_timestamp(value) is False


@pytest.mark.parametrize("value", [True, ])
def test_bools_are_not_timestamps(value):
    assert is_timestamp(value) is False


@pytest.mark.parametrize("value", [None, [], [1], {}, (1,), object(), b"123", 1 + 2j])
def test_other_types_are_not_timestamps(value):
    assert is_timestamp(value) is False


def test_special_float_strings():
    assert is_timestamp("nan") is True
    assert is_timestamp("inf") is True


def test_special_floats():
    assert is_timestamp(float("inf")) is True
    assert is_timestamp(float("nan")) is True


def test_returns_bool():
    assert isinstance(is_timestamp(5), bool)
    assert isinstance(is_timestamp("x"), bool)
