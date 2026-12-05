import pytest

import attr
from attr.validators import in_, instance_of, optional


def make(v):
    @attr.s
    class C:
        x = attr.ib(validator=v)

    return C


def test_none_is_accepted():
    C = make(optional(instance_of(int)))
    assert C(None).x is None


def test_valid_value_passes():
    C = make(optional(instance_of(int)))
    assert C(42).x == 42


def test_invalid_value_raises():
    C = make(optional(instance_of(int)))
    with pytest.raises(TypeError):
        C("42")


def test_list_of_validators_all_applied():
    C = make(optional([instance_of(int), in_([1, 2])]))
    assert C(None).x is None
    assert C(1).x == 1
    with pytest.raises(ValueError):
        C(3)
    with pytest.raises(TypeError):
        C("1")


def test_tuple_of_validators_all_applied():
    C = make(optional((instance_of(int), in_([1, 2]))))
    assert C(2).x == 2
    with pytest.raises(ValueError):
        C(5)


def test_empty_list_accepts_anything():
    C = make(optional([]))
    assert C("anything").x == "anything"
    assert C(None).x is None


def test_inner_validator_not_called_for_none():
    calls = []

    def v(inst, a, value):
        calls.append(value)

    C = make(optional(v))
    C(None)
    assert calls == []
    C(1)
    assert calls == [1]


def test_falsy_non_none_values_are_validated():
    C = make(optional(instance_of(str)))
    with pytest.raises(TypeError):
        C(0)
    assert C("").x == ""


def test_repr_mentions_optional():
    assert "optional" in repr(optional(instance_of(int)))


def test_non_callable_validator_fails_on_validation():
    C = make(optional(5))
    with pytest.raises(TypeError):
        C(1)


def test_missing_argument_raises():
    with pytest.raises(TypeError):
        optional()
