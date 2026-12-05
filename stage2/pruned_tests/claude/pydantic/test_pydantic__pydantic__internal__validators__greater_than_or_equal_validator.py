from decimal import Decimal
from fractions import Fraction
import datetime

import pytest

from pydantic._internal._validators import greater_than_or_equal_validator


def test_greater_returns_value():
    assert greater_than_or_equal_validator(5, 3) == 5


def test_equal_returns_value():
    assert greater_than_or_equal_validator(3, 3) == 3


def test_returns_same_object():
    x = Decimal('10.5')
    assert greater_than_or_equal_validator(x, 1) is x


def test_less_raises_known_error():
    with pytest.raises(Exception) as exc_info:
        greater_than_or_equal_validator(2, 3)
    err = exc_info.value
    assert type(err).__name__ == 'PydanticKnownError'
    assert err.type == 'greater_than_equal'
    assert err.context == {'ge': 3}


def test_error_message():
    with pytest.raises(Exception) as exc_info:
        greater_than_or_equal_validator(1, 2)
    assert 'greater than or equal to 2' in str(exc_info.value)


def test_floats():
    assert greater_than_or_equal_validator(1.5, 1.5) == 1.5
    with pytest.raises(Exception):
        greater_than_or_equal_validator(1.4999, 1.5)


def test_negative_numbers():
    assert greater_than_or_equal_validator(-1, -2) == -1
    with pytest.raises(Exception):
        greater_than_or_equal_validator(-3, -2)


def test_decimal_and_fraction():
    assert greater_than_or_equal_validator(Decimal('1.0'), 1) == Decimal('1.0')
    assert greater_than_or_equal_validator(Fraction(1, 2), 0.5) == Fraction(1, 2)


def test_strings_compared_lexicographically():
    assert greater_than_or_equal_validator('b', 'a') == 'b'
    with pytest.raises(Exception):
        greater_than_or_equal_validator('a', 'b')


def test_dates():
    d = datetime.date(2024, 1, 2)
    assert greater_than_or_equal_validator(d, datetime.date(2024, 1, 1)) == d


def test_nan_fails():
    with pytest.raises(Exception) as exc_info:
        greater_than_or_equal_validator(float('nan'), 0)
    assert not isinstance(exc_info.value, TypeError)


def test_infinity():
    assert greater_than_or_equal_validator(float('inf'), 10**10) == float('inf')


def test_incompatible_types_raise_type_error():
    with pytest.raises(TypeError, match="Unable to apply constraint 'ge' to supplied value abc"):
        greater_than_or_equal_validator('abc', 1)


def test_none_raises_type_error():
    with pytest.raises(TypeError, match="constraint 'ge'"):
        greater_than_or_equal_validator(None, 0)


def test_ge_context_uses_repr_for_strings():
    with pytest.raises(Exception) as exc_info:
        greater_than_or_equal_validator('a', 'z')
    assert 'z' in str(exc_info.value)
