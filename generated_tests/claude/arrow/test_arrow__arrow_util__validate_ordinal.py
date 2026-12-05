import datetime

import pytest
from arrow.util import validate_ordinal


@pytest.mark.parametrize("value", [1, 100, 737000, datetime.date.max.toordinal()])
def test_valid_ordinals_return_none(value):
    assert validate_ordinal(value) is None


def test_today_ordinal_valid():
    assert validate_ordinal(datetime.date(2024, 1, 1).toordinal()) is None


def test_min_ordinal_boundary():
    assert validate_ordinal(datetime.date.min.toordinal()) is None


@pytest.mark.parametrize("value", [0, -1, -1000])
def test_below_min_raises_value_error(value):
    with pytest.raises(ValueError, match="out of range"):
        validate_ordinal(value)


def test_above_max_raises_value_error():
    with pytest.raises(ValueError, match="out of range"):
        validate_ordinal(datetime.date.max.toordinal() + 1)


def test_huge_value_raises_value_error():
    with pytest.raises(ValueError):
        validate_ordinal(10**12)


@pytest.mark.parametrize("value", [True, False])
def test_bool_raises_type_error(value):
    with pytest.raises(TypeError, match="Ordinal must be an integer"):
        validate_ordinal(value)


@pytest.mark.parametrize("value", [1.0, 737000.5, "737000", None, [1], (1,), b"1"])
def test_non_int_raises_type_error(value):
    with pytest.raises(TypeError):
        validate_ordinal(value)


def test_type_error_message_contains_type():
    with pytest.raises(TypeError) as exc:
        validate_ordinal("x")
    assert "str" in str(exc.value)
