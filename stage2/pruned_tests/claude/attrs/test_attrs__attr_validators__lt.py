import pytest

import attr
from attr.validators import lt


@attr.s
class C:
    x = attr.ib(validator=lt(10))


def test_value_less_than_bound_passes():
    assert C(9).x == 9


def test_value_equal_to_bound_raises():
    with pytest.raises(ValueError):
        C(10)


def test_value_greater_than_bound_raises():
    with pytest.raises(ValueError):
        C(11)


def test_error_message_mentions_operator_and_bound():
    with pytest.raises(ValueError) as exc:
        C(15)
    msg = str(exc.value)
    assert "<" in msg
    assert "10" in msg
    assert "15" in msg


def test_float_just_below_bound():
    @attr.s
    class F:
        x = attr.ib(validator=lt(1.0))

    assert F(0.9999).x == 0.9999
    with pytest.raises(ValueError):
        F(1.0)


def test_negative_bound():
    @attr.s
    class N:
        x = attr.ib(validator=lt(-5))

    assert N(-6).x == -6
    with pytest.raises(ValueError):
        N(-5)


def test_incomparable_type_raises_type_error():
    with pytest.raises(TypeError):
        C("string")


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        C(None)


def test_validator_callable_directly():
    v = lt(0)
    a = attr.fields(C).x
    v(None, a, -1)
    with pytest.raises(ValueError):
        v(None, a, 0)


def test_repr_contains_info():
    r = repr(lt(3))
    assert "<" in r
    assert "3" in r


def test_equality_of_validators():
    assert lt(1) == lt(1)
    assert lt(1) != lt(2)


def test_missing_argument_raises():
    with pytest.raises(TypeError):
        lt()
