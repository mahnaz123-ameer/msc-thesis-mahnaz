import enum

import pytest

import attr
from attr.validators import in_


def make(options):
    @attr.s
    class C:
        x = attr.ib(validator=in_(options))

    return C


def test_value_in_list_passes():
    C = make([1, 2, 3])
    assert C(2).x == 2


def test_value_not_in_list_raises_value_error():
    C = make([1, 2, 3])
    with pytest.raises(ValueError):
        C(4)


def test_error_args_contain_details():
    C = make([1, 2, 3])
    with pytest.raises(ValueError) as exc:
        C(4)
    msg, attribute, options, value = exc.value.args
    assert "'x' must be in" in msg
    assert attribute.name == "x"
    assert value == 4
    assert options == (1, 2, 3)


def test_tuple_options():
    C = make(("a", "b"))
    assert C("a").x == "a"
    with pytest.raises(ValueError):
        C("c")


def test_set_options():
    C = make({"a", "b"})
    assert C("b").x == "b"
    with pytest.raises(ValueError):
        C("z")


def test_dict_options_checks_keys():
    C = make({"k1": 1, "k2": 2})
    assert C("k1").x == "k1"
    with pytest.raises(ValueError):
        C(1)


def test_string_options_substring_semantics():
    C = make("abc")
    assert C("b").x == "b"
    assert C("ab").x == "ab"
    with pytest.raises(ValueError):
        C("d")


def test_enum_options():
    class Color(enum.Enum):
        RED = 1
        GREEN = 2

    C = make(Color)
    assert C(Color.RED).x is Color.RED


def test_empty_options_rejects_everything():
    C = make([])
    with pytest.raises(ValueError):
        C(None)


def test_list_converted_to_tuple_and_hashable():
    v = in_([1, 2])
    assert v.options == (1, 2)
    hash(v)


def test_set_and_dict_converted_to_tuple():
    assert isinstance(in_({1}).options, tuple)
    assert isinstance(in_({"a": 1}).options, tuple)


def test_repr_uses_original_options():
    r = repr(in_([1, 2]))
    assert "[1, 2]" in r


def test_unhashable_value_in_tuple():
    C = make([[1], [2]])
    assert C([1]).x == [1]


def test_options_not_supporting_in_raises_type_error():
    C = make(42)
    with pytest.raises(TypeError):
        C(1)


def test_missing_argument_raises():
    with pytest.raises(TypeError):
        in_()
