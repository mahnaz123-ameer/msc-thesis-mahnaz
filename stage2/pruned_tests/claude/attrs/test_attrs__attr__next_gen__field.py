import pytest

import attr
from attr import Factory, NOTHING, define, fields
from attr.exceptions import FrozenInstanceError

from attr._next_gen import field


def test_field_without_define_returns_attribute_marker():
    f = field()
    # Does nothing on its own; it returns a counting/marker object usable by attrs
    assert f is not None
    assert f._default is NOTHING


def test_required_field_without_default():
    @define
    class C:
        x: int = field()

    assert C(1).x == 1
    with pytest.raises(TypeError):
        C()


def test_default_value_used():
    @define
    class C:
        x: int = field(default=42)

    assert C().x == 42
    assert C(3).x == 3


def test_factory_creates_new_instance_each_time():
    @define
    class C:
        items: list = field(factory=list)

    a, b = C(), C()
    assert a.items == []
    assert a.items is not b.items


def test_default_factory_object():
    @define
    class C:
        items: dict = field(default=Factory(dict))

    assert C().items == {}
    assert C().items is not C().items


def test_default_and_factory_together_raises():
    with pytest.raises(ValueError):
        field(default=1, factory=list)


def test_factory_must_be_callable():
    with pytest.raises(ValueError):
        field(factory=5)


def test_validator_runs_and_raises():
    def positive(inst, attribute, value):
        if value <= 0:
            raise ValueError("must be positive")

    @define
    class C:
        x: int = field(validator=positive)

    assert C(1).x == 1
    with pytest.raises(ValueError, match="positive"):
        C(-1)


def test_list_of_validators_all_run():
    calls = []

    def v1(inst, a, v):
        calls.append("v1")

    def v2(inst, a, v):
        calls.append("v2")

    @define
    class C:
        x: int = field(validator=[v1, v2])

    C(1)
    assert calls == ["v1", "v2"]


def test_converter_applied_before_validator():
    seen = []

    def check(inst, a, v):
        seen.append(v)

    @define
    class C:
        x: int = field(converter=int, validator=check)

    c = C("7")
    assert c.x == 7
    assert seen == [7]


def test_repr_false_omits_attribute():
    @define
    class C:
        x: int = field(repr=False)
        y: int = field(default=2)

    r = repr(C(1))
    assert "x=" not in r
    assert "y=2" in r


def test_repr_callable_used():
    @define
    class C:
        x: str = field(repr=lambda v: "<hidden>")

    assert "x=<hidden>" in repr(C("secret"))


def test_eq_false_excludes_from_comparison():
    @define
    class C:
        x: int
        y: int = field(eq=False)

    assert C(1, 2) == C(1, 3)
    assert C(1, 2) != C(2, 2)


def test_eq_callable_key():
    @define
    class C:
        name: str = field(eq=str.lower)

    assert C("ABC") == C("abc")


def test_order_false_excludes_from_ordering():
    @define(order=True)
    class C:
        x: int
        y: int = field(order=False)

    assert C(1, 100) < C(2, 0)
    assert not (C(1, 0) < C(1, 100))


def test_init_false_uses_default():
    @define
    class C:
        x: int = field(init=False, default=10)

    c = C()
    assert c.x == 10
    with pytest.raises(TypeError):
        C(5)


def test_metadata_stored():
    @define
    class C:
        x: int = field(metadata={"unit": "cm"})

    assert fields(C).x.metadata["unit"] == "cm"


def test_metadata_default_empty():
    @define
    class C:
        x: int = field()

    assert dict(fields(C).x.metadata) == {}


def test_type_argument_stored():
    C = attr.make_class("C", {"x": field(type=int)})
    assert fields(C).x.type is int


def test_kw_only_field():
    @define
    class C:
        x: int = field(kw_only=True)

    assert C(x=1).x == 1
    with pytest.raises(TypeError):
        C(1)


def test_alias_changes_init_parameter_name():
    @define
    class C:
        _x: int = field(alias="value")

    c = C(value=3)
    assert c._x == 3
    assert fields(C)._x.alias == "value"


def test_default_alias_strips_underscore():
    @define
    class C:
        _x: int = field()

    assert C(x=4)._x == 4


def test_on_setattr_hook():
    def double(inst, attribute, value):
        return value * 2

    @define
    class C:
        x: int = field(on_setattr=double)

    c = C(1)
    c.x = 5
    assert c.x == 10


def test_on_setattr_no_op_on_frozen_like_setting():
    @define(on_setattr=attr.setters.frozen)
    class C:
        x: int = field(on_setattr=attr.setters.NO_OP)
        y: int = field(default=0)

    c = C(1)
    c.x = 2
    assert c.x == 2
    with pytest.raises(FrozenInstanceError):
        c.y = 1


def test_hash_without_eq_raises():
    with pytest.raises(ValueError):
        @define
        class C:
            x: int = field(eq=False, order=True)


def test_positional_arguments_not_allowed():
    with pytest.raises(TypeError):
        field(1)
