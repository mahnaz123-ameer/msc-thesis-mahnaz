import pytest

import attr
from attr.validators import le


@attr.s
class C:
    x = attr.ib(validator=le(10))


def test_value_less_than_bound_passes():
    assert C(9).x == 9


def test_value_equal_to_bound_passes():
    assert C(10).x == 10


def test_value_greater_than_bound_raises():
    with pytest.raises(ValueError):
        C(11)


def test_error_message_mentions_operator_and_bound():
    with pytest.raises(ValueError) as exc:
        C(15)
    msg = str(exc.value)
    assert "<=" in msg
    assert "10" in msg
    assert "15" in msg


def test_float_values():
    @attr.s
    class F:
        x = attr.ib(validator=le(1.5))

    assert F(1.5).x == 1.5
    with pytest.raises(ValueError):
        F(1.5001)


def test_negative_bound():
    @attr.s
    class N:
        x = attr.ib(validator=le(-5))

    assert N(-5).x == -5
    assert N(-100).x == -100
    with pytest.raises(ValueError):
        N(-4)


def test_incomparable_type_raises_type_error():
    with pytest.raises(TypeError):
        C("string")


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        C(None)


def test_validator_callable_directly():
    v = le(0)
    a = attr.fields(C).x
    v(None, a, 0)
    with pytest.raises(ValueError):
        v(None, a, 1)


def test_repr_contains_info():
    r = repr(le(3))
    assert "<=" in r
    assert "3" in r


def test_equality_of_validators():
    assert le(1) == le(1)
    assert le(1) != le(2)


def test_missing_argument_raises():
    with pytest.raises(TypeError):
        le()
