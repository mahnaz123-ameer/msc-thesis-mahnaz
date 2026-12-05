import pytest

import attr
from attr.validators import ne


@attr.s
class C:
    x = attr.ib(validator=ne(0))


def test_different_value_passes():
    assert C(1).x == 1
    assert C(-1).x == -1


def test_equal_value_raises():
    with pytest.raises(ValueError):
        C(0)


def test_equal_value_of_other_numeric_type_raises():
    with pytest.raises(ValueError):
        C(0.0)
    with pytest.raises(ValueError):
        C(False)


def test_error_message_mentions_operator_and_value():
    with pytest.raises(ValueError) as exc:
        C(0)
    assert "!=" in str(exc.value)


def test_non_numeric_value_different_type_passes():
    # operator.ne doesn't raise for unrelated types; they're simply not equal
    assert C("0").x == "0"
    assert C(None).x is None


def test_string_bound():
    @attr.s
    class S:
        x = attr.ib(validator=ne(""))

    assert S("a").x == "a"
    with pytest.raises(ValueError):
        S("")


def test_none_bound():
    @attr.s
    class N:
        x = attr.ib(validator=ne(None))

    assert N(0).x == 0
    with pytest.raises(ValueError):
        N(None)


def test_validator_callable_directly():
    v = ne(5)
    a = attr.fields(C).x
    v(None, a, 4)
    with pytest.raises(ValueError):
        v(None, a, 5)


def test_repr_contains_info():
    r = repr(ne(3))
    assert "!=" in r
    assert "3" in r


def test_equality_of_validators():
    assert ne(1) == ne(1)
    assert ne(1) != ne(2)


def test_missing_argument_raises():
    with pytest.raises(TypeError):
        ne()
