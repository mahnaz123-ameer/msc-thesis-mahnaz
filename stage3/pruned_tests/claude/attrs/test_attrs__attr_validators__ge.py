import pytest

import attr
from attr.validators import ge


@attr.s
class C:
    x = attr.ib(validator=ge(10))


def test_value_greater_than_bound_passes():
    assert C(11).x == 11


def test_value_equal_to_bound_passes():
    assert C(10).x == 10


def test_value_less_than_bound_raises():
    with pytest.raises(ValueError):
        C(9)


def test_error_message_mentions_operator_and_bound():
    with pytest.raises(ValueError) as exc:
        C(5)
    msg = str(exc.value)
    assert ">=" in msg
    assert "10" in msg
    assert "5" in msg


def test_float_values():
    v = ge(1.5)

    @attr.s
    class F:
        x = attr.ib(validator=v)

    assert F(1.5).x == 1.5
    with pytest.raises(ValueError):
        F(1.4999)


def test_negative_bound():
    @attr.s
    class N:
        x = attr.ib(validator=ge(-5))

    assert N(-5).x == -5
    assert N(0).x == 0
    with pytest.raises(ValueError):
        N(-6)


def test_works_with_non_numeric_comparable():
    @attr.s
    class S:
        x = attr.ib(validator=ge("m"))

    assert S("z").x == "z"
    with pytest.raises(ValueError):
        S("a")


def test_incomparable_type_raises_type_error():
    with pytest.raises(TypeError):
        C("string")


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        C(None)


def test_validator_callable_directly():
    v = ge(0)
    a = attr.fields(C).x
    v(None, a, 0)
    with pytest.raises(ValueError):
        v(None, a, -1)


def test_repr_contains_info():
    r = repr(ge(3))
    assert ">=" in r
    assert "3" in r


def test_validators_with_same_bound_equal():
    assert ge(1) == ge(1)
    assert ge(1) != ge(2)


def test_missing_argument_raises():
    with pytest.raises(TypeError):
        ge()
