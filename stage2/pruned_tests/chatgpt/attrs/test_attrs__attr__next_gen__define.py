import pytest

from attr._next_gen import define


def test_define_as_direct_decorator():
    @define
    class Example:
        x: int

    obj = Example(10)

    assert obj.x == 10
    assert repr(obj) == "Example(x=10)"


def test_define_with_parentheses():
    @define()
    class Example:
        x: int

    assert Example(5).x == 5


def test_define_with_multiple_attributes():
    @define
    class Example:
        x: int
        y: str
        z: float

    obj = Example(1, "hello", 2.5)

    assert obj.x == 1
    assert obj.y == "hello"
    assert obj.z == 2.5


def test_define_generates_equality():
    @define
    class Example:
        x: int

    assert Example(1) == Example(1)
    assert Example(1) != Example(2)


def test_define_does_not_equal_different_types():
    @define
    class Example:
        x: int

    @define
    class Other:
        x: int

    assert Example(1) != Other(1)


def test_define_generates_repr():
    @define
    class Example:
        name: str

    assert repr(Example("Alice")) == "Example(name='Alice')"


def test_define_with_default_values():
    @define
    class Example:
        x: int
        y: int = 10

    obj = Example(5)

    assert obj.x == 5
    assert obj.y == 10


def test_define_with_default_factory():
    from attr import Factory

    @define
    class Example:
        values: list = Factory(list)

    first = Example()
    second = Example()

    assert first.values == []
    assert second.values == []
    assert first.values is not second.values


def test_define_with_no_attributes():
    @define
    class Empty:
        pass

    obj = Empty()

    assert repr(obj) == "Empty()"
    assert obj == Empty()


def test_define_with_slots():
    @define(slots=True)
    class Example:
        x: int

    obj = Example(1)

    assert obj.x == 1
    assert not hasattr(obj, "__dict__")


def test_define_without_slots():
    @define(slots=False)
    class Example:
        x: int

    obj = Example(1)

    assert obj.x == 1
    assert hasattr(obj, "__dict__")


def test_define_frozen_class():
    from attr.exceptions import FrozenInstanceError

    @define(frozen=True)
    class Example:
        x: int

    obj = Example(1)

    with pytest.raises(FrozenInstanceError):
        obj.x = 2


def test_define_frozen_class_is_hashable():
    @define(frozen=True)
    class Example:
        x: int

    obj = Example(1)

    assert hash(obj) == hash(Example(1))


def test_define_mutable_class_is_unhashable_by_default():
    @define
    class Example:
        x: int

    with pytest.raises(TypeError):
        hash(Example(1))


def test_define_unsafe_hash():
    @define(unsafe_hash=True)
    class Example:
        x: int

    obj = Example(1)

    assert isinstance(hash(obj), int)


def test_define_eq_false():
    @define(eq=False)
    class Example:
        x: int

    first = Example(1)
    second = Example(1)

    assert first is not second
    assert first != second


def test_define_ordering():
    @define(order=True)
    class Example:
        x: int

    assert Example(1) < Example(2)
    assert Example(1) <= Example(1)
    assert Example(2) > Example(1)
    assert Example(2) >= Example(2)


def test_define_ordering_different_types():
    @define(order=True)
    class Example:
        x: int

    @define(order=True)
    class Other:
        x: int

    with pytest.raises(TypeError):
        Example(1) < Other(2)


def test_define_keyword_only():
    @define(kw_only=True)
    class Example:
        x: int
        y: int

    obj = Example(x=1, y=2)

    assert obj.x == 1
    assert obj.y == 2

    with pytest.raises(TypeError):
        Example(1, 2)


def test_define_mixed_keyword_only_attributes():
    @define
    class Example:
        x: int
        y: int = __import__("attr").field(kw_only=True)

    obj = Example(1, y=2)

    assert obj.x == 1
    assert obj.y == 2

    with pytest.raises(TypeError):
        Example(1, 2)


def test_define_match_args():
    @define
    class Example:
        x: int
        y: int

    assert Example.__match_args__ == ("x", "y")


def test_define_match_args_disabled():
    @define(match_args=False)
    class Example:
        x: int
        y: int

    assert not hasattr(Example, "__match_args__")


def test_define_auto_attribs_true():
    @define(auto_attribs=True)
    class Example:
        x: int = 1
        y: str = "hello"

    obj = Example()

    assert obj.x == 1
    assert obj.y == "hello"


def test_define_auto_attribs_false():
    from attr import field

    @define(auto_attribs=False)
    class Example:
        x = field(default=10)

    assert Example().x == 10


def test_define_ignores_class_variables():
    from typing import ClassVar

    @define
    class Example:
        x: int
        category: ClassVar[str] = "test"

    obj = Example(1)

    assert obj.x == 1
    assert obj.category == "test"


def test_define_with_these_argument():
    from attr import ib

    @define(these={"x": ib(), "y": ib(default=20)})
    class Example:
        pass

    obj = Example(10)

    assert obj.x == 10
    assert obj.y == 20


def test_define_these_preserves_class_attributes():
    from attr import ib

    @define(these={"x": ib()})
    class Example:
        existing = "preserved"

    obj = Example(1)

    assert obj.x == 1
    assert obj.existing == "preserved"


def test_define_with_init_disabled():
    @define(init=False)
    class Example:
        x: int

    obj = Example.__new__(Example)
    obj.x = 10

    assert obj.x == 10


def test_define_with_repr_disabled():
    @define(repr=False)
    class Example:
        x: int

    assert repr(Example(1)) != "Example(x=1)"


def test_define_with_eq_disabled():
    @define(eq=False)
    class Example:
        x: int

    assert Example(1) != Example(1)


def test_define_with_str_enabled():
    @define(str=True)
    class Example:
        x: int

    obj = Example(1)

    assert str(obj) == repr(obj)


def test_define_with_weakref_slot():
    import weakref

    @define(slots=True, weakref_slot=True)
    class Example:
        x: int

    obj = Example(1)

    assert weakref.ref(obj)() is obj


def test_define_without_weakref_slot():
    import weakref

    @define(slots=True, weakref_slot=False)
    class Example:
        x: int

    with pytest.raises(TypeError):
        weakref.ref(Example(1))


def test_define_cache_hash():
    @define(frozen=True, cache_hash=True)
    class Example:
        x: int

    obj = Example(1)

    first_hash = hash(obj)
    second_hash = hash(obj)

    assert first_hash == second_hash


def test_define_cache_hash_requires_hashing():
    with pytest.raises(TypeError):

        @define(cache_hash=True, eq=False)
        class Example:
            x: int


def test_define_inheritance():
    @define
    class Parent:
        x: int

    @define
    class Child(Parent):
        y: int

    obj = Child(1, 2)

    assert obj.x == 1
    assert obj.y == 2


def test_define_inherits_frozen_behavior():
    from attr.exceptions import FrozenInstanceError

    @define(frozen=True)
    class Parent:
        x: int

    @define
    class Child(Parent):
        y: int

    obj = Child(1, 2)

    with pytest.raises(FrozenInstanceError):
        obj.y = 3


def test_define_invalid_unannotated_attribute():
    from attr import field
    from attr.exceptions import UnannotatedAttributeError

    with pytest.raises(UnannotatedAttributeError):

        @define(auto_attribs=True)
        class Example:
            x = field()


def test_define_invalid_field_order():
    from attr import field

    with pytest.raises(ValueError):

        @define
        class Example:
            x: int = field(default=1)
            y: int


def test_define_invalid_slots_with_inheritance():
    @define(slots=True)
    class Parent:
        x: int

    @define(slots=True)
    class Child(Parent):
        y: int

    obj = Child(1, 2)

    assert obj.x == 1
    assert obj.y == 2






































