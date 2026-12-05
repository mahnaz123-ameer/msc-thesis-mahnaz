import pytest

import attr
from attr.validators import gt


@attr.s
class C:
    x = attr.ib(validator=gt(10))


def test_value_greater_than_bound_passes():
    assert C(11).x == 11


def test_value_equal_to_bound_raises():
    with pytest.raises(ValueError):
        C(10)


def test_value_less_than_bound_raises():
    with pytest.raises(ValueError):
        C(9)


def test_error_message_mentions_operator_and_bound():
    with pytest.raises(ValueError) as exc:
        C(5)
    msg = str(exc.value)
    assert ">" in msg
    assert "10" in msg
    assert "5" in msg


def test_float_just_above_bound():
    @attr.s
    class F:
        x = attr.ib(validator=gt(0.0))

    assert F(1e-9).x == 1e-9
    with pytest.raises(ValueError):
        F(0.0)


def test_negative_bound():
    @attr.s
    class N:
        x = attr.ib(validator=gt(-5))

    assert N(-4).x == -4
    with pytest.raises(ValueError):
        N(-5)


def test_incomparable_type_raises_type_error():
    with pytest.raises(TypeError):
        C("string")


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        C(None)


def test_validator_callable_directly():
    v = gt(0)
    a = attr.fields(C).x
    v(None, a, 1)
    with pytest.raises(ValueError):
        v(None, a, 0)


def test_repr_contains_info():
    r = repr(gt(3))
    assert ">" in r
    assert "3" in r


def test_equality_of_validators():
    assert gt(1) == gt(1)
    assert gt(1) != gt(2)


def test_missing_argument_raises():
    with pytest.raises(TypeError):
        gt()
