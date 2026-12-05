import copy
import pickle
import weakref

import pytest

import attr
from attr.exceptions import (
    FrozenInstanceError,
    UnannotatedAttributeError,
)

from attr._make import attrs


# ---------- Module-level classes (needed for pickling) ----------

@attrs(slots=True)
class SlottedPoint:
    x = attr.ib()
    y = attr.ib()


@attrs
class DictPoint:
    x = attr.ib()
    y = attr.ib()


# ---------- Decorator usage ----------

def test_bare_decorator_usage():
    @attrs
    class C:
        x = attr.ib()

    assert C(1).x == 1
    assert attr.has(C)


def test_decorator_with_parentheses():
    @attrs()
    class C:
        x = attr.ib()

    assert C(1).x == 1
    assert attr.has(C)


def test_none_returns_wrapper_function():
    wrap = attrs()
    assert callable(wrap)
    assert not isinstance(wrap, type)


def test_direct_call_with_class():
    class C:
        x = attr.ib()

    D = attrs(C)
    assert D(5).x == 5


def test_class_without_attributes():
    @attrs
    class C:
        pass

    assert C() == C()
    assert attr.fields(C) == ()


def test_attributes_collected_in_definition_order():
    @attrs
    class C:
        b = attr.ib()
        a = attr.ib()

    assert [f.name for f in attr.fields(C)] == ["b", "a"]


def test_counting_attrs_removed_from_class_body():
    @attrs
    class C:
        x = attr.ib(default=1)

    assert not isinstance(C.__dict__.get("x"), type(attr.ib()))


# ---------- __init__ ----------

def test_init_generated_by_default():
    @attrs
    class C:
        x = attr.ib()
        y = attr.ib(default=2)

    c = C(1)
    assert (c.x, c.y) == (1, 2)


def test_init_false_adds_attrs_init():
    @attrs(init=False)
    class C:
        x = attr.ib()

        def __init__(self, v):
            self.__attrs_init__(v * 2)

    assert C(3).x == 6
    assert hasattr(C, "__attrs_init__")


def test_init_false_keeps_object_init():
    @attrs(init=False)
    class C:
        x = attr.ib()

    with pytest.raises(TypeError):
        C(1)


def test_post_init_is_called():
    @attrs
    class C:
        x = attr.ib()

        def __attrs_post_init__(self):
            self.y = self.x + 1

    assert C(1).y == 2


def test_pre_init_is_called():
    calls = []

    @attrs
    class C:
        x = attr.ib()

        def __attrs_pre_init__(self):
            calls.append("pre")

    C(1)
    assert calls == ["pre"]


# ---------- repr / str ----------

def test_repr_generated_by_default():
    @attrs
    class C:
        x = attr.ib()

    assert repr(C(1)).endswith("C(x=1)")


def test_repr_false_uses_object_repr():
    @attrs(repr=False)
    class C:
        x = attr.ib()

    assert repr(C(1)).startswith("<")


def test_repr_ns_emits_deprecation_warning():
    with pytest.warns(DeprecationWarning, match="repr_ns"):
        @attrs(repr_ns="Outer")
        class C:
            x = attr.ib()

    assert repr(C(1)) == "Outer.C(x=1)"


def test_no_warning_without_repr_ns(recwarn):
    @attrs
    class C:
        x = attr.ib()

    assert not [w for w in recwarn if issubclass(w.category, DeprecationWarning)]


def test_str_false_by_default():
    @attrs
    class C:
        x = attr.ib()

    assert "__str__" not in C.__dict__


def test_str_true_adds_str_equal_to_repr():
    @attrs(str=True)
    class C:
        x = attr.ib()

    assert "__str__" in C.__dict__
    assert str(C(1)) == repr(C(1))


# ---------- eq / order / cmp ----------

def test_eq_generated_by_default():
    @attrs
    class C:
        x = attr.ib()

    assert C(1) == C(1)
    assert C(1) != C(2)


def test_eq_false_uses_identity():
    @attrs(eq=False)
    class C:
        x = attr.ib()

    assert C(1) != C(1)
    c = C(1)
    assert c == c


def test_eq_different_classes_not_equal():
    @attrs
    class A:
        x = attr.ib()

    @attrs
    class B:
        x = attr.ib()

    assert A(1) != B(1)


def test_order_generated_by_default():
    @attrs
    class C:
        x = attr.ib()

    assert C(1) < C(2)
    assert C(2) >= C(2)
    assert sorted([C(3), C(1), C(2)]) == [C(1), C(2), C(3)]


def test_order_false():
    @attrs(order=False)
    class C:
        x = attr.ib()

    with pytest.raises(TypeError):
        C(1) < C(2)


def test_order_with_different_classes_raises():
    @attrs
    class A:
        x = attr.ib()

    @attrs
    class B:
        x = attr.ib()

    with pytest.raises(TypeError):
        A(1) < B(2)


def test_eq_false_disables_order():
    @attrs(eq=False)
    class C:
        x = attr.ib()

    with pytest.raises(TypeError):
        C(1) < C(2)


def test_eq_false_order_true_raises_value_error():
    with pytest.raises(ValueError):
        attrs(eq=False, order=True)


def test_cmp_false_disables_eq_and_order():
    @attrs(cmp=False)
    class C:
        x = attr.ib()

    assert C(1) != C(1)
    with pytest.raises(TypeError):
        C(1) < C(2)


def test_cmp_mixed_with_eq_raises_value_error():
    with pytest.raises(ValueError):
        attrs(cmp=True, eq=True)


def test_cmp_mixed_with_order_raises_value_error():
    with pytest.raises(ValueError):
        attrs(cmp=True, order=True)


def test_nan_values_are_not_equal():
    @attrs
    class C:
        x = attr.ib()

    assert C(float("nan")) != C(float("nan"))


# ---------- hashing ----------

def test_default_class_is_unhashable():
    @attrs
    class C:
        x = attr.ib()

    assert C.__hash__ is None
    with pytest.raises(TypeError):
        hash(C(1))


def test_hash_true_makes_hashable():
    @attrs(hash=True)
    class C:
        x = attr.ib()

    assert hash(C(1)) == hash(C(1))


def test_unsafe_hash_true_makes_hashable():
    @attrs(unsafe_hash=True)
    class C:
        x = attr.ib()

    assert hash(C(1)) == hash(C(1))


def test_unsafe_hash_overrides_hash():
    @attrs(hash=True, unsafe_hash=False)
    class C:
        x = attr.ib()

    # unsafe_hash=False wins: hashing is left alone (identity hash)
    c = C(1)
    assert hash(c) == object.__hash__(c)


def test_unsafe_hash_true_overrides_hash_false():
    @attrs(hash=False, unsafe_hash=True)
    class C:
        x = attr.ib()

    assert hash(C(1)) == hash(C(1))


def test_hash_false_with_eq_false_keeps_identity_hash():
    @attrs(hash=False, eq=False)
    class C:
        x = attr.ib()

    a = C(1)
    assert hash(a) == object.__hash__(a)


def test_eq_false_leaves_identity_hash():
    @attrs(eq=False)
    class C:
        x = attr.ib()

    c = C(1)
    assert hash(c) == object.__hash__(c)


def test_frozen_with_eq_is_hashable():
    @attrs(frozen=True)
    class C:
        x = attr.ib()

    assert hash(C(1)) == hash(C(1))
    assert {C(1), C(1)} == {C(1)}


@pytest.mark.parametrize("value", [1, 0, "yes", object()])
def test_invalid_hash_value_raises_type_error(value):
    with pytest.raises(TypeError, match="Invalid value for hash"):
        @attrs(hash=value)
        class C:
            x = attr.ib()


def test_invalid_unsafe_hash_value_raises_type_error():
    with pytest.raises(TypeError, match="Invalid value for hash"):
        @attrs(unsafe_hash="yes")
        class C:
            x = attr.ib()


def test_cache_hash_with_hash_true():
    @attrs(hash=True, cache_hash=True)
    class C:
        x = attr.ib()

    assert hash(C((1,))) == hash(C((1,)))


def test_cache_hash_caches_value():
    calls = []

    class Key:
        def __hash__(self):
            calls.append(1)
            return 42

        def __eq__(self, other):
            return True

    @attrs(hash=True, cache_hash=True)
    class C:
        k = attr.ib()

    c = C(Key())
    hash(c)
    hash(c)
    assert len(calls) == 1


def test_cache_hash_with_frozen():
    @attrs(frozen=True, cache_hash=True)
    class C:
        x = attr.ib()

    assert hash(C(1)) == hash(C(1))


def test_cache_hash_without_hashing_raises_type_error():
    with pytest.raises(TypeError, match="cache_hash"):
        @attrs(cache_hash=True)
        class C:
            x = attr.ib()


def test_cache_hash_with_hash_false_raises_type_error():
    with pytest.raises(TypeError, match="cache_hash"):
        @attrs(hash=False, cache_hash=True)
        class C:
            x = attr.ib()


def test_cache_hash_with_init_false_raises_type_error():
    with pytest.raises(TypeError, match="init must be True"):
        @attrs(hash=True, cache_hash=True, init=False)
        class C:
            x = attr.ib()


# ---------- frozen ----------

def test_frozen_prevents_assignment():
    @attrs(frozen=True)
    class C:
        x = attr.ib()

    c = C(1)
    with pytest.raises(FrozenInstanceError):
        c.x = 2


def test_frozen_prevents_deletion():
    @attrs(frozen=True)
    class C:
        x = attr.ib()

    with pytest.raises(FrozenInstanceError):
        del C(1).x


def test_frozen_base_makes_subclass_frozen():
    @attrs(frozen=True)
    class Base:
        x = attr.ib()

    @attrs
    class Sub(Base):
        y = attr.ib()

    s = Sub(1, 2)
    with pytest.raises(FrozenInstanceError):
        s.y = 3


def test_evolve_works_on_frozen():
    @attrs(frozen=True)
    class C:
        x = attr.ib()
        y = attr.ib()

    c = attr.evolve(C(1, 2), y=5)
    assert (c.x, c.y) == (1, 5)


def test_non_frozen_allows_assignment():
    @attrs
    class C:
        x = attr.ib()

    c = C(1)
    c.x = 2
    assert c.x == 2


# ---------- slots / weakref ----------

def test_slots_creates_slotted_class():
    @attrs(slots=True)
    class C:
        x = attr.ib()

    c = C(1)
    assert "__slots__" in C.__dict__
    assert not hasattr(c, "__dict__")
    with pytest.raises(AttributeError):
        c.y = 2


def test_slots_has_weakref_slot_by_default():
    @attrs(slots=True)
    class C:
        x = attr.ib()

    c = C(1)
    assert weakref.ref(c)() is c


def test_slots_without_weakref_slot():
    @attrs(slots=True, weakref_slot=False)
    class C:
        x = attr.ib()

    with pytest.raises(TypeError):
        weakref.ref(C(1))


def test_dict_class_has_dict():
    @attrs
    class C:
        x = attr.ib()

    c = C(1)
    c.extra = 3
    assert c.extra == 3


def test_slotted_class_pickles():
    p = SlottedPoint(1, 2)
    assert pickle.loads(pickle.dumps(p)) == p
    assert "__getstate__" in SlottedPoint.__dict__


def test_dict_class_pickles():
    p = DictPoint(1, 2)
    assert pickle.loads(pickle.dumps(p)) == p


def test_dict_class_has_no_getstate_by_default():
    assert "__setstate__" not in DictPoint.__dict__


def test_getstate_setstate_false_on_slots():
    @attrs(slots=True, getstate_setstate=False)
    class C:
        x = attr.ib()

    assert "__setstate__" not in C.__dict__


def test_getstate_setstate_true_on_dict_class():
    @attrs(getstate_setstate=True)
    class C:
        x = attr.ib()

    assert "__getstate__" in C.__dict__
    assert "__setstate__" in C.__dict__


def test_slotted_copy():
    p = SlottedPoint(1, [2])
    q = copy.deepcopy(p)
    assert p == q
    assert p.y is not q.y


# ---------- auto_attribs ----------

def test_auto_attribs_collects_annotations():
    @attrs(auto_attribs=True)
    class C:
        x: int
        y: str = "a"

    c = C(1)
    assert (c.x, c.y) == (1, "a")
    assert attr.fields(C).x.type is int


def test_auto_attribs_ignores_classvar():
    import typing

    @attrs(auto_attribs=True)
    class C:
        x: int
        y: typing.ClassVar[int] = 5

    assert [f.name for f in attr.fields(C)] == ["x"]


def test_auto_attribs_unannotated_attrib_raises():
    with pytest.raises(UnannotatedAttributeError):
        @attrs(auto_attribs=True)
        class C:
            x: int
            y = attr.ib()


def test_without_auto_attribs_annotations_ignored():
    @attrs
    class C:
        x: int
        y = attr.ib()

    assert [f.name for f in attr.fields(C)] == ["y"]


def test_auto_attribs_mutable_default_with_factory():
    @attrs(auto_attribs=True)
    class C:
        items: list = attr.Factory(list)

    a, b = C(), C()
    a.items.append(1)
    assert b.items == []


# ---------- kw_only ----------

def test_kw_only_class():
    @attrs(kw_only=True)
    class C:
        x = attr.ib()
        y = attr.ib()

    assert C(x=1, y=2).y == 2
    with pytest.raises(TypeError):
        C(1, 2)


def test_kw_only_allows_mandatory_after_default():
    @attrs(kw_only=True)
    class C:
        x = attr.ib(default=0)
        y = attr.ib()

    assert C(y=1).x == 0


def test_mandatory_after_default_without_kw_only_raises():
    with pytest.raises(ValueError):
        @attrs
        class C:
            x = attr.ib(default=0)
            y = attr.ib()


def test_kw_only_force_overrides_attribute_setting():
    @attrs(kw_only=True)
    class C:
        x = attr.ib(kw_only=False)

    with pytest.raises(TypeError):
        C(1)
    assert C(x=1).x == 1


def test_kw_only_without_force_respects_attribute_setting():
    @attrs(kw_only=True, force_kw_only=False)
    class C:
        x = attr.ib(kw_only=False)
        y = attr.ib()

    c = C(1, y=2)
    assert (c.x, c.y) == (1, 2)
    with pytest.raises(TypeError):
        C(1, 2)


def test_force_kw_only_has_no_effect_without_kw_only():
    @attrs(force_kw_only=True)
    class C:
        x = attr.ib()

    assert C(1).x == 1


# ---------- these ----------

def test_these_defines_attributes():
    class C:
        pass

    D = attrs(C, these={"x": attr.ib(), "y": attr.ib(default=3)})
    d = D(1)
    assert (d.x, d.y) == (1, 3)


def test_these_keeps_order():
    class C:
        pass

    D = attrs(C, these={"b": attr.ib(), "a": attr.ib()})
    assert [f.name for f in attr.fields(D)] == ["b", "a"]


def test_these_does_not_remove_class_attributes():
    class C:
        x = 42

    D = attrs(C, these={"y": attr.ib()})
    assert D.x == 42
    assert [f.name for f in attr.fields(D)] == ["y"]


# ---------- auto_detect ----------

def test_auto_detect_keeps_own_repr():
    @attrs(auto_detect=True)
    class C:
        x = attr.ib()

        def __repr__(self):
            return "custom"

    assert repr(C(1)) == "custom"


def test_auto_detect_keeps_own_init():
    @attrs(auto_detect=True)
    class C:
        x = attr.ib()

        def __init__(self):
            self.x = 99

    assert C().x == 99


def test_auto_detect_keeps_own_eq():
    @attrs(auto_detect=True)
    class C:
        x = attr.ib()

        def __eq__(self, other):
            return True

        def __ne__(self, other):
            return False

    assert C(1) == C(2)


def test_auto_detect_keeps_own_hash():
    @attrs(auto_detect=True)
    class C:
        x = attr.ib()

        def __hash__(self):
            return 7

    assert hash(C(1)) == 7


def test_without_auto_detect_overrides_own_repr():
    @attrs
    class C:
        x = attr.ib()

        def __repr__(self):
            return "custom"

    assert repr(C(1)) != "custom"


def test_explicit_true_overrides_auto_detect():
    @attrs(auto_detect=True, repr=True)
    class C:
        x = attr.ib()

        def __repr__(self):
            return "custom"

    assert repr(C(1)) != "custom"


def test_auto_detect_own_setattr_with_frozen_raises():
    with pytest.raises(ValueError, match="custom __setattr__"):
        @attrs(auto_detect=True, frozen=True)
        class C:
            x = attr.ib()

            def __setattr__(self, name, value):
                object.__setattr__(self, name, value)


def test_own_setattr_with_frozen_without_auto_detect_is_allowed():
    @attrs(frozen=True)
    class C:
        x = attr.ib()

        def __setattr__(self, name, value):
            object.__setattr__(self, name, value)

    with pytest.raises(FrozenInstanceError):
        C(1).x = 2


# ---------- auto_exc ----------

def test_auto_exc_creates_exception_class():
    @attrs(auto_exc=True)
    class MyError(Exception):
        code = attr.ib()
        msg = attr.ib()

    e = MyError(1, "bad")
    assert e.code == 1
    assert e.args == (1, "bad")
    with pytest.raises(MyError):
        raise e


def test_auto_exc_uses_identity_equality_and_hash():
    @attrs(auto_exc=True)
    class MyError(Exception):
        code = attr.ib()

    a, b = MyError(1), MyError(1)
    assert a != b
    assert hash(a) == object.__hash__(a)


def test_auto_exc_ignored_for_non_exception():
    @attrs(auto_exc=True)
    class C:
        x = attr.ib()

    assert C(1) == C(1)


def test_without_auto_exc_exception_uses_value_equality():
    @attrs
    class MyError(Exception):
        code = attr.ib()

    assert MyError(1) == MyError(1)


# ---------- on_setattr ----------

def test_on_setattr_none_adds_no_hooks():
    @attrs
    class C:
        x = attr.ib(converter=int, validator=attr.validators.gt(0))

    c = C("1")
    c.x = "-5"
    assert c.x == "-5"


def test_on_setattr_list_is_piped():
    @attrs(on_setattr=[attr.setters.convert, attr.setters.validate])
    class C:
        x = attr.ib(converter=int, validator=attr.validators.gt(0))

    c = C("1")
    c.x = "5"
    assert c.x == 5
    with pytest.raises(ValueError):
        c.x = "-1"


def test_on_setattr_tuple_is_piped():
    @attrs(on_setattr=(attr.setters.convert,))
    class C:
        x = attr.ib(converter=int)

    c = C("1")
    c.x = "7"
    assert c.x == 7


def test_on_setattr_frozen_hook():
    @attrs(on_setattr=attr.setters.frozen)
    class C:
        x = attr.ib()

    with pytest.raises(attr.exceptions.FrozenAttributeError):
        C(1).x = 2


def test_on_setattr_with_frozen_class_raises():
    with pytest.raises(ValueError):
        @attrs(frozen=True, on_setattr=attr.setters.validate)
        class C:
            x = attr.ib()


# ---------- field_transformer ----------

def test_field_transformer_is_applied():
    seen = []

    def transformer(cls, fields):
        seen.append(cls.__name__)
        return [f.evolve(default=0) for f in fields]

    @attrs(field_transformer=transformer)
    class C:
        x = attr.ib()

    assert seen == ["C"]
    assert C().x == 0


def test_field_transformer_can_reorder_fields():
    def transformer(cls, fields):
        return list(reversed(fields))

    @attrs(field_transformer=transformer)
    class C:
        a = attr.ib()
        b = attr.ib()

    assert [f.name for f in attr.fields(C)] == ["b", "a"]


# ---------- match_args ----------

def test_match_args_added_by_default():
    @attrs
    class C:
        x = attr.ib()
        y = attr.ib(kw_only=True)

    assert C.__match_args__ == ("x",)


def test_match_args_false():
    @attrs(match_args=False)
    class C:
        x = attr.ib()

    assert "__match_args__" not in C.__dict__


def test_own_match_args_is_kept():
    @attrs
    class C:
        __match_args__ = ("custom",)
        x = attr.ib()

    assert C.__match_args__ == ("custom",)


def test_pattern_matching_works():
    @attrs
    class C:
        x = attr.ib()
        y = attr.ib()

    match C(1, 2):
        case C(a, b):
            result = (a, b)
    assert result == (1, 2)


# ---------- inheritance / collect_by_mro ----------

def test_subclass_inherits_attributes():
    @attrs
    class Base:
        x = attr.ib()

    @attrs
    class Sub(Base):
        y = attr.ib()

    s = Sub(1, 2)
    assert (s.x, s.y) == (1, 2)
    assert [f.name for f in attr.fields(Sub)] == ["x", "y"]
    assert attr.fields(Sub).x.inherited is True


def _diamond(collect_by_mro):
    @attrs(collect_by_mro=collect_by_mro)
    class A:
        x = attr.ib(default=10)

    @attrs(collect_by_mro=collect_by_mro)
    class B(A):
        pass

    @attrs(collect_by_mro=collect_by_mro)
    class C(A):
        x = attr.ib(default=50)

    @attrs(collect_by_mro=collect_by_mro)
    class D(B, C):
        pass

    return D


def test_collect_by_mro_true_follows_mro():
    D = _diamond(True)
    assert D().x == 50


def test_collect_by_mro_false_mimics_dataclasses():
    D = _diamond(False)
    assert D().x == 10


# ---------- __replace__ ----------

def test_replace_supported_on_python_3_13():
    import sys

    @attrs
    class C:
        x = attr.ib()
        y = attr.ib()

    if sys.version_info >= (3, 13):
        assert copy.replace(C(1, 2), y=3) == C(1, 3)
    else:
        assert "__replace__" not in C.__dict__


# ---------- Invalid inputs ----------

def test_unknown_keyword_raises_type_error():
    with pytest.raises(TypeError):
        attrs(bogus=True)


def test_decorating_non_class_raises():
    with pytest.raises((TypeError, AttributeError)):
        attrs(42)


def test_these_with_non_attrib_values_raises():
    class C:
        pass

    with pytest.raises((TypeError, AttributeError)):
        attrs(C, these={"x": 1})


def test_invalid_hash_detected_only_when_class_is_wrapped():
    wrap = attrs(hash="bad")
    assert callable(wrap)

    class C:
        x = attr.ib()

    with pytest.raises(TypeError):
        wrap(C)


def test_eq_order_conflict_detected_before_wrapping():
    with pytest.raises(ValueError):
        attrs(None, eq=False, order=True)
