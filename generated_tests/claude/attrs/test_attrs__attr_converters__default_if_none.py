import pytest

import attr
from attr import NOTHING, Factory

from attr.converters import default_if_none


# ---------- Normal cases: default ----------

def test_none_replaced_by_default():
    assert default_if_none(42)(None) == 42


def test_non_none_value_passes_through():
    assert default_if_none(42)(7) == 7


def test_non_none_value_is_same_object():
    obj = object()
    assert default_if_none("x")(obj) is obj


@pytest.mark.parametrize("value", [0, "", False, [], {}, 0.0, (), b""])
def test_falsy_values_are_not_replaced(value):
    assert default_if_none("default")(value) is value


def test_default_keyword_argument():
    assert default_if_none(default="d")(None) == "d"


def test_default_none_returns_none():
    conv = default_if_none(None)
    assert conv(None) is None
    assert conv(1) == 1


def test_mutable_default_is_shared():
    default = []
    conv = default_if_none(default)
    a = conv(None)
    b = conv(None)
    assert a is default
    assert a is b


def test_default_value_type_unchanged():
    assert isinstance(default_if_none(3.5)(None), float)


def test_converter_is_reusable():
    conv = default_if_none("d")
    assert [conv(None), conv("a"), conv(None)] == ["d", "a", "d"]


# ---------- Normal cases: factory ----------

def test_factory_called_for_none():
    assert default_if_none(factory=list)(None) == []


def test_factory_creates_new_object_each_time():
    conv = default_if_none(factory=list)
    a = conv(None)
    b = conv(None)
    assert a == b == []
    assert a is not b


def test_factory_not_called_for_non_none():
    calls = []

    def factory():
        calls.append(1)
        return "made"

    conv = default_if_none(factory=factory)
    assert conv("given") == "given"
    assert calls == []


def test_factory_called_once_per_none():
    calls = []

    def factory():
        calls.append(1)
        return len(calls)

    conv = default_if_none(factory=factory)
    assert conv(None) == 1
    assert conv(None) == 2
    assert len(calls) == 2


def test_factory_returning_none():
    assert default_if_none(factory=lambda: None)(None) is None


def test_factory_lambda():
    assert default_if_none(factory=lambda: {"k": 1})(None) == {"k": 1}


# ---------- Factory instance as default ----------

def test_factory_instance_as_default():
    conv = default_if_none(Factory(dict))
    a = conv(None)
    b = conv(None)
    assert a == {}
    assert a is not b


def test_factory_instance_takes_self_false_explicit():
    conv = default_if_none(Factory(set, takes_self=False))
    assert conv(None) == set()


def test_factory_instance_with_takes_self_raises_value_error():
    with pytest.raises(ValueError, match="takes_self"):
        default_if_none(Factory(lambda self: 1, takes_self=True))


def test_factory_instance_passes_through_non_none():
    assert default_if_none(Factory(list))([1]) == [1]


# ---------- Integration with attrs ----------

def test_used_as_attrs_converter_with_default():
    @attr.s
    class C:
        x = attr.ib(converter=default_if_none("fallback"))

    assert C(None).x == "fallback"
    assert C("given").x == "given"


def test_used_as_attrs_converter_with_factory():
    @attr.s
    class C:
        items = attr.ib(converter=default_if_none(factory=list))

    a, b = C(None), C(None)
    a.items.append(1)
    assert b.items == []


def test_attrs_default_none_is_converted():
    @attr.s
    class C:
        x = attr.ib(default=None, converter=default_if_none(0))

    assert C().x == 0


def test_combined_with_pipe():
    conv = attr.converters.pipe(default_if_none("0"), int)
    assert conv(None) == 0
    assert conv("5") == 5


def test_runs_on_setattr_with_define():
    @attr.define
    class C:
        x: int = attr.field(converter=default_if_none(1))

    c = C(None)
    assert c.x == 1
    c.x = None
    assert c.x == 1


# ---------- Invalid inputs ----------

def test_no_arguments_raises_type_error():
    with pytest.raises(TypeError, match="either `default` or `factory`"):
        default_if_none()


def test_explicit_nothing_raises_type_error():
    with pytest.raises(TypeError, match="Must pass either"):
        default_if_none(NOTHING)


def test_explicit_nothing_and_none_factory_raises_type_error():
    with pytest.raises(TypeError, match="Must pass either"):
        default_if_none(default=NOTHING, factory=None)


def test_both_default_and_factory_raises_type_error():
    with pytest.raises(TypeError, match="but not both"):
        default_if_none(default=1, factory=list)


def test_default_none_with_factory_raises_type_error():
    with pytest.raises(TypeError, match="but not both"):
        default_if_none(default=None, factory=list)


def test_non_callable_factory_fails_when_used():
    conv = default_if_none(factory=5)
    assert conv("x") == "x"
    with pytest.raises(TypeError):
        conv(None)


def test_factory_requiring_arguments_fails_when_used():
    conv = default_if_none(factory=lambda a: a)
    with pytest.raises(TypeError):
        conv(None)


def test_factory_exception_propagates():
    def boom():
        raise RuntimeError("boom")

    conv = default_if_none(factory=boom)
    with pytest.raises(RuntimeError, match="boom"):
        conv(None)


def test_unknown_keyword_raises_type_error():
    with pytest.raises(TypeError):
        default_if_none(value=1)


def test_converter_requires_argument():
    with pytest.raises(TypeError):
        default_if_none(1)()


# ---------- Parametrized table ----------

@pytest.mark.parametrize(
    "kwargs, value, expected",
    [
        ({"default": 0}, None, 0),
        ({"default": 0}, 5, 5),
        ({"default": "a"}, None, "a"),
        ({"default": "a"}, "", ""),
        ({"factory": list}, None, []),
        ({"factory": list}, [1], [1]),
        ({"default": Factory(tuple)}, None, ()),
        ({"default": False}, None, False),
    ],
)
def test_default_if_none_table(kwargs, value, expected):
    assert default_if_none(**kwargs)(value) == expected
