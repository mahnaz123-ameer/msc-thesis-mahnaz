import copy
import pickle
import sys
import typing
import weakref

import pytest

import attr
from attr import setters
from attr.exceptions import (
    FrozenInstanceError,
    UnannotatedAttributeError,
)

from attr._next_gen import define


# ---------- Module-level classes (needed for pickling) ----------

@define
class PicklePoint:
    x: int
    y: int


# ---------- Decorator usage ----------

def test_bare_decorator():
    @define
    class C:
        x: int

    assert C(1).x == 1
    assert attr.has(C)


def test_decorator_with_parentheses():
    @define()
    class C:
        x: int

    assert C(1).x == 1


def test_none_returns_wrapper():
    wrap = define()
    assert callable(wrap)
    assert not isinstance(wrap, type)


def test_direct_call():
    class C:
        x: int

    assert define(C)(2).x == 2


def test_options_are_keyword_only():
    with pytest.raises(TypeError):
        define(None, None)


def test_empty_class():
    @define
    class C:
        pass

    assert C() == C()
    assert attr.fields(C) == ()


# ---------- auto_attribs guessing ----------

def test_annotations_are_collected_by_default():
    @define
    class C:
        x: int
        y: str = "a"

    assert [f.name for f in attr.fields(C)] == ["x", "y"]
    assert C(1).y == "a"


def test_annotated_fields_with_field_calls():
    @define
    class C:
        x: int = attr.field(default=5)
        y: list = attr.field(factory=list)

    c = C()
    assert (c.x, c.y) == (5, [])


def test_unannotated_field_falls_back_to_field_collection():
    @define
    class C:
        x = attr.field()
        y: int = 3  # plain annotated class attribute, not a field

    assert [f.name for f in attr.fields(C)] == ["x"]
    assert C.y == 3


def test_auto_attribs_true_with_unannotated_field_raises():
    with pytest.raises(UnannotatedAttributeError):
        @define(auto_attribs=True)
        class C:
            x: int
            y = attr.field()


def test_auto_attribs_false_ignores_annotations():
    @define(auto_attribs=False)
    class C:
        x: int
        y = attr.field()

    assert [f.name for f in attr.fields(C)] == ["y"]


def test_classvar_is_ignored():
    @define
    class C:
        x: int
        counter: typing.ClassVar[int] = 0

    assert [f.name for f in attr.fields(C)] == ["x"]


def test_unannotated_plain_attribute_is_ignored():
    @define
    class C:
        x: int
        CONST = 7

    assert [f.name for f in attr.fields(C)] == ["x"]
    assert C.CONST == 7


def test_field_types_recorded():
    @define
    class C:
        x: int
        y: str

    assert attr.fields(C).x.type is int
    assert attr.fields(C).y.type is str


# ---------- slots ----------

def test_slotted_by_default():
    @define
    class C:
        x: int

    c = C(1)
    assert "__slots__" in C.__dict__
    assert not hasattr(c, "__dict__")
    with pytest.raises(AttributeError):
        c.other = 1


def test_slots_false_creates_dict_class():
    @define(slots=False)
    class C:
        x: int

    c = C(1)
    c.other = 2
    assert c.other == 2


def test_weakref_slot_by_default():
    @define
    class C:
        x: int

    c = C(1)
    assert weakref.ref(c)() is c


def test_weakref_slot_false():
    @define(weakref_slot=False)
    class C:
        x: int

    with pytest.raises(TypeError):
        weakref.ref(C(1))


def test_slotted_class_pickles():
    p = PicklePoint(1, 2)
    assert pickle.loads(pickle.dumps(p)) == p


def test_getstate_setstate_false():
    @define(getstate_setstate=False)
    class C:
        x: int

    assert "__getstate__" not in C.__dict__


# ---------- on_setattr defaults ----------

def test_mutable_class_runs_converters_on_setattr():
    @define
    class C:
        x: int = attr.field(converter=int)

    c = C("1")
    c.x = "5"
    assert c.x == 5


def test_mutable_class_runs_validators_on_setattr():
    @define
    class C:
        x: int = attr.field(validator=attr.validators.gt(0))

    c = C(1)
    with pytest.raises(ValueError):
        c.x = -1
    assert c.x == 1


def test_setattr_via_setattr_function_is_hooked():
    @define
    class C:
        x: int = attr.field(converter=int)

    c = C(1)
    setattr(c, "x", "9")
    assert c.x == 9


def test_no_op_disables_default_hooks():
    @define(on_setattr=setters.NO_OP)
    class C:
        x: int = attr.field(converter=int, validator=attr.validators.gt(0))

    c = C("1")
    c.x = "-5"
    assert c.x == "-5"


def test_custom_on_setattr_replaces_default():
    @define(on_setattr=setters.convert)
    class C:
        x: int = attr.field(converter=int, validator=attr.validators.gt(0))

    c = C(1)
    c.x = "-5"  # converted, not validated
    assert c.x == -5


def test_on_setattr_list_is_piped():
    seen = []

    def record(inst, at, value):
        seen.append(value)
        return value

    @define(on_setattr=[setters.convert, record])
    class C:
        x: int = attr.field(converter=int)

    c = C(1)
    c.x = "3"
    assert seen == [3]
    assert c.x == 3


def test_on_setattr_frozen_hook():
    @define(on_setattr=setters.frozen)
    class C:
        x: int

    with pytest.raises(attr.exceptions.FrozenAttributeError):
        C(1).x = 2


# ---------- frozen ----------

def test_frozen_prevents_assignment():
    @define(frozen=True)
    class C:
        x: int

    with pytest.raises(FrozenInstanceError):
        C(1).x = 2


def test_frozen_runs_converters_in_init_only():
    @define(frozen=True)
    class C:
        x: int = attr.field(converter=int)

    assert C("4").x == 4


def test_frozen_with_on_setattr_raises():
    with pytest.raises(ValueError):
        @define(frozen=True, on_setattr=setters.convert)
        class C:
            x: int


def test_subclass_of_frozen_is_frozen():
    @define(frozen=True)
    class Base:
        x: int

    @define
    class Sub(Base):
        y: int

    s = Sub(1, 2)
    with pytest.raises(FrozenInstanceError):
        s.y = 3


def test_subclass_of_frozen_with_on_setattr_raises():
    @define(frozen=True)
    class Base:
        x: int

    with pytest.raises(ValueError, match="frozen-ness was inherited"):
        @define(on_setattr=setters.convert)
        class Sub(Base):
            y: int


def test_subclass_of_frozen_with_on_setattr_list_raises():
    @define(frozen=True)
    class Base:
        x: int

    with pytest.raises(ValueError, match="frozen-ness was inherited"):
        @define(on_setattr=[setters.convert])
        class Sub(Base):
            y: int


def test_subclass_of_frozen_with_no_op_is_allowed():
    @define(frozen=True)
    class Base:
        x: int

    @define(on_setattr=setters.NO_OP)
    class Sub(Base):
        y: int

    with pytest.raises(FrozenInstanceError):
        Sub(1, 2).x = 5


def test_frozen_in_second_base_is_detected():
    class Mixin:
        pass

    @define(frozen=True)
    class Base:
        x: int

    @define
    class Sub(Mixin, Base):
        y: int

    with pytest.raises(FrozenInstanceError):
        Sub(1, 2).y = 0


def test_frozen_instances_are_hashable():
    @define(frozen=True)
    class C:
        x: int

    assert hash(C(1)) == hash(C(1))
    assert len({C(1), C(1), C(2)}) == 2


def test_evolve_frozen():
    @define(frozen=True)
    class C:
        x: int
        y: int

    assert attr.evolve(C(1, 2), y=3) == C(1, 3)


# ---------- eq / order / hash ----------

def test_eq_by_default():
    @define
    class C:
        x: int

    assert C(1) == C(1)
    assert C(1) != C(2)


def test_order_false_by_default():
    @define
    class C:
        x: int

    with pytest.raises(TypeError):
        C(1) < C(2)


def test_order_true():
    @define(order=True)
    class C:
        x: int

    assert C(1) < C(2)
    assert sorted([C(3), C(1)]) == [C(1), C(3)]


def test_eq_false_uses_identity():
    @define(eq=False)
    class C:
        x: int

    assert C(1) != C(1)
    c = C(1)
    assert hash(c) == object.__hash__(c)


def test_eq_false_order_true_raises():
    with pytest.raises(ValueError):
        @define(eq=False, order=True)
        class C:
            x: int


def test_mutable_class_is_unhashable():
    @define
    class C:
        x: int

    with pytest.raises(TypeError):
        hash(C(1))


def test_unsafe_hash_true():
    @define(unsafe_hash=True)
    class C:
        x: int

    assert hash(C(1)) == hash(C(1))


def test_hash_alias():
    @define(hash=True)
    class C:
        x: int

    assert hash(C(1)) == hash(C(1))


def test_unsafe_hash_takes_precedence_over_hash():
    @define(hash=False, unsafe_hash=True)
    class C:
        x: int

    assert hash(C(1)) == hash(C(1))


def test_cache_hash_with_frozen():
    @define(frozen=True, cache_hash=True)
    class C:
        x: int

    assert hash(C(1)) == hash(C(1))


def test_cache_hash_without_hashing_raises():
    with pytest.raises(TypeError):
        @define(cache_hash=True)
        class C:
            x: int


def test_invalid_hash_value_raises():
    with pytest.raises(TypeError):
        @define(unsafe_hash="yes")
        class C:
            x: int


def test_nan_not_equal():
    @define
    class C:
        x: float

    assert C(float("nan")) != C(float("nan"))


# ---------- repr / str / init ----------

def test_repr_generated():
    @define
    class C:
        x: int

    assert repr(C(1)).endswith("C(x=1)")


def test_repr_false():
    @define(repr=False)
    class C:
        x: int

    assert repr(C(1)).startswith("<")


def test_str_true():
    @define(str=True)
    class C:
        x: int

    assert str(C(1)) == repr(C(1))


def test_init_false_adds_attrs_init():
    @define(init=False)
    class C:
        x: int

        def __init__(self, v):
            self.__attrs_init__(v + 1)

    assert C(1).x == 2


def test_private_attribute_name_stripped_in_init():
    @define
    class C:
        _x: int

    assert C(x=3)._x == 3


def test_post_init_called():
    @define
    class C:
        x: int
        y: int = attr.field(init=False)

        def __attrs_post_init__(self):
            self.y = self.x * 2

    assert C(2).y == 4


# ---------- auto_detect ----------

def test_auto_detect_keeps_own_repr():
    @define
    class C:
        x: int

        def __repr__(self):
            return "mine"

    assert repr(C(1)) == "mine"


def test_auto_detect_keeps_own_eq():
    @define
    class C:
        x: int

        def __eq__(self, other):
            return True

    assert C(1) == C(2)


def test_auto_detect_keeps_own_init():
    @define
    class C:
        x: int

        def __init__(self):
            self.x = 42

    assert C().x == 42


def test_auto_detect_false_overrides_own_repr():
    @define(auto_detect=False)
    class C:
        x: int

        def __repr__(self):
            return "mine"

    assert repr(C(1)) != "mine"


def test_explicit_true_overrides_auto_detect():
    @define(repr=True)
    class C:
        x: int

        def __repr__(self):
            return "mine"

    assert repr(C(1)) != "mine"


def test_own_setattr_with_frozen_raises():
    with pytest.raises(ValueError):
        @define(frozen=True)
        class C:
            x: int

            def __setattr__(self, name, value):
                object.__setattr__(self, name, value)


def test_own_getstate_disables_generated_pickling():
    @define
    class C:
        x: int

        def __getstate__(self):
            return {"x": self.x}

        def __setstate__(self, state):
            object.__setattr__(self, "x", state["x"])

    assert C.__getstate__(C(1)) == {"x": 1}


# ---------- auto_exc ----------

def test_exceptions_compare_by_identity():
    @define
    class MyError(Exception):
        code: int

    a, b = MyError(1), MyError(1)
    assert a != b
    assert hash(a) == object.__hash__(a)


def test_exception_args_populated():
    @define
    class MyError(Exception):
        code: int
        msg: str = "x"

    e = MyError(1)
    assert e.args == (1, "x")
    with pytest.raises(MyError):
        raise e


def test_auto_exc_false_uses_value_equality():
    @define(auto_exc=False)
    class MyError(Exception):
        code: int

    assert MyError(1) == MyError(1)


# ---------- kw_only / force_kw_only ----------

def test_kw_only():
    @define(kw_only=True)
    class C:
        x: int
        y: int = 0

    assert C(x=1).y == 0
    with pytest.raises(TypeError):
        C(1)


def test_kw_only_respects_field_level_false():
    @define(kw_only=True)
    class C:
        x: int = attr.field(kw_only=False)
        y: int = 0

    assert C(1, y=2).x == 1


def test_kw_only_does_not_affect_base_attributes():
    @define
    class Base:
        a: int

    @define(kw_only=True)
    class Sub(Base):
        b: int

    s = Sub(1, b=2)
    assert (s.a, s.b) == (1, 2)


def test_force_kw_only_affects_base_and_field_level():
    @define
    class Base:
        a: int

    @define(kw_only=True, force_kw_only=True)
    class Sub(Base):
        b: int = attr.field(kw_only=False)

    with pytest.raises(TypeError):
        Sub(1, 2)
    assert Sub(a=1, b=2).b == 2


def test_mandatory_after_default_raises():
    with pytest.raises(ValueError):
        @define
        class C:
            x: int = 0
            y: int


# ---------- these ----------

def test_these_argument():
    class C:
        z = 9

    D = define(C, these={"x": attr.field(), "y": attr.field(default=2)})
    d = D(1)
    assert (d.x, d.y) == (1, 2)
    assert D.z == 9


# ---------- field_transformer ----------

def test_field_transformer():
    def transformer(cls, fields):
        return [f.evolve(converter=int) if f.type is int else f for f in fields]

    @define(field_transformer=transformer)
    class C:
        x: int
        y: str

    assert C("3", "a").x == 3


# ---------- match_args ----------

def test_match_args_default():
    @define
    class C:
        x: int
        y: int = attr.field(kw_only=True, default=0)

    assert C.__match_args__ == ("x",)


def test_match_args_false():
    @define(match_args=False)
    class C:
        x: int

    assert "__match_args__" not in C.__dict__


def test_structural_pattern_matching():
    @define
    class Point:
        x: int
        y: int

    match Point(1, 2):
        case Point(a, b):
            result = a + b
    assert result == 3


# ---------- collect_by_mro (always True) ----------

def test_collects_attributes_by_mro():
    @define
    class A:
        x: int = 10

    @define
    class B(A):
        pass

    @define
    class C(A):
        x: int = 50

    @define
    class D(B, C):
        pass

    assert D().x == 50


def test_subclass_inherits_and_extends():
    @define
    class Base:
        a: int

    @define
    class Sub(Base):
        b: int

    assert [f.name for f in attr.fields(Sub)] == ["a", "b"]


# ---------- misc ----------

def test_attrs_init_subclass_called():
    seen = []

    @define
    class Base:
        @classmethod
        def __attrs_init_subclass__(cls):
            seen.append(cls.__name__)

    @define
    class Sub(Base):
        x: int

    assert seen == ["Sub"]


@pytest.mark.skipif(sys.version_info < (3, 13), reason="copy.replace is 3.13+")
def test_copy_replace():
    @define
    class C:
        x: int
        y: int

    assert copy.replace(C(1, 2), y=5) == C(1, 5)


def test_deepcopy():
    @define
    class C:
        x: list

    c = C([1])
    d = copy.deepcopy(c)
    assert c == d and c.x is not d.x


# ---------- Invalid inputs ----------

def test_unknown_keyword_raises():
    with pytest.raises(TypeError):
        define(bogus=True)


def test_cmp_not_accepted():
    with pytest.raises(TypeError):
        define(cmp=True)


def test_decorating_non_class_raises():
    with pytest.raises((TypeError, AttributeError)):
        define(42)


def test_these_with_non_field_values_raises():
    class C:
        pass

    with pytest.raises((TypeError, AttributeError)):
        define(C, these={"x": 1})
