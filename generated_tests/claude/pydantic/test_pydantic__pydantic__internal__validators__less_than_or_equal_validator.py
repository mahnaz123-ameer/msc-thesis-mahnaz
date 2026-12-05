from decimal import Decimal
import datetime

import pytest

from pydantic._internal._validators import less_than_or_equal_validator


def test_less_returns_value():
    assert less_than_or_equal_validator(3, 5) == 3


def test_equal_returns_value():
    assert less_than_or_equal_validator(5, 5) == 5


def test_returns_same_object():
    x = Decimal('0.5')
    assert less_than_or_equal_validator(x, 1) is x


def test_greater_raises_known_error():
    with pytest.raises(Exception) as exc_info:
        less_than_or_equal_validator(6, 5)
    err = exc_info.value
    assert type(err).__name__ == 'PydanticKnownError'
    assert err.type == 'less_than_equal'
    assert err.context == {'le': 5}


def test_error_message():
    with pytest.raises(Exception) as exc_info:
        less_than_or_equal_validator(10, 2)
    assert 'less than or equal to 2' in str(exc_info.value)


def test_floats():
    assert less_than_or_equal_validator(0.1, 0.1) == 0.1
    with pytest.raises(Exception):
        less_than_or_equal_validator(0.10001, 0.1)


def test_negative_numbers():
    assert less_than_or_equal_validator(-5, -1) == -5
    with pytest.raises(Exception):
        less_than_or_equal_validator(0, -1)


def test_mixed_numeric_types():
    assert less_than_or_equal_validator(1, 1.0) == 1
    assert less_than_or_equal_validator(Decimal('1'), 2) == Decimal('1')


def test_strings():
    assert less_than_or_equal_validator('a', 'b') == 'a'
    with pytest.raises(Exception):
        less_than_or_equal_validator('c', 'b')


def test_datetimes():
    dt = datetime.datetime(2020, 1, 1)
    assert less_than_or_equal_validator(dt, datetime.datetime(2021, 1, 1)) == dt


def test_nan_fails():
    with pytest.raises(Exception) as exc_info:
        less_than_or_equal_validator(float('nan'), 100)
    assert not isinstance(exc_info.value, TypeError)


def test_negative_infinity():
    assert less_than_or_equal_validator(float('-inf'), -10**10) == float('-inf')


def test_incompatible_types_raise_type_error():
    with pytest.raises(TypeError, match="Unable to apply constraint 'le' to supplied value abc"):
        less_than_or_equal_validator('abc', 1)


def test_none_raises_type_error():
    with pytest.raises(TypeError, match="constraint 'le'"):
        less_than_or_equal_validator(None, 1)


def test_list_compare():
    assert less_than_or_equal_validator([1, 2], [1, 3]) == [1, 2]
