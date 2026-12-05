import pytest
from attr._make import attrs


def test_attrs_can_be_used_as_direct_decorator():
    @attrs
    class User:
        name = __import__("attr").ib()

    user = User("Alice")

    assert user.name == "Alice"


def test_attrs_can_be_used_with_parentheses():
    @attrs()
    class User:
        name = __import__("attr").ib()

    user = User("Alice")

    assert user.name == "Alice"


def test_attrs_generates_init_method():
    @attrs
    class Person:
        name = __import__("attr").ib()
        age = __import__("attr").ib()

    person = Person("Alice", 25)

    assert person.name == "Alice"
    assert person.age == 25


def test_attrs_generates_repr_method():
    @attrs
    class Person:
        name = __import__("attr").ib()

    person = Person("Alice")

    assert repr(person) == "Person(name='Alice')"


def test_attrs_generates_equality_method():
    @attrs
    class Person:
        name = __import__("attr").ib()
        age = __import__("attr").ib()

    assert Person("Alice", 25) == Person("Alice", 25)
    assert Person("Alice", 25) != Person("Bob", 25)


def test_attrs_generates_ordering_methods():
    @attrs(order=True)
    class Number:
        value = __import__("attr").ib()

    assert Number(1) < Number(2)
    assert Number(2) > Number(1)
    assert Number(1) <= Number(1)
    assert Number(2) >= Number(2)


def test_attrs_generates_hash_for_frozen_class():
    @attrs(frozen=True)
    class Point:
        x = __import__("attr").ib()
        y = __import__("attr").ib()

    point = Point(1, 2)

    assert isinstance(hash(point), int)
    assert hash(point) == hash(Point(1, 2))


def test_frozen_class_prevents_attribute_assignment():
    @attrs(frozen=True)
    class Person:
        name = __import__("attr").ib()

    person = Person("Alice")

    with pytest.raises(AttributeError):
        person.name = "Bob"


def test_non_frozen_class_allows_attribute_assignment():
    @attrs
    class Person:
        name = __import__("attr").ib()

    person = Person("Alice")
    person.name = "Bob"

    assert person.name == "Bob"


def test_slots_can_be_enabled():
    @attrs(slots=True)
    class Person:
        name = __import__("attr").ib()

    person = Person("Alice")

    assert person.name == "Alice"
    assert not hasattr(person, "__dict__")


def test_slots_can_be_disabled():
    @attrs(slots=False)
    class Person:
        name = __import__("attr").ib()

    person = Person("Alice")

    assert hasattr(person, "__dict__")


def test_weakref_slot_allows_weak_references():
    import weakref

    @attrs(slots=True, weakref_slot=True)
    class Person:
        name = __import__("attr").ib()

    person = Person("Alice")

    assert weakref.ref(person)() is person


def test_str_method_is_generated_when_enabled():
    @attrs(str=True)
    class Person:
        name = __import__("attr").ib()

    person = Person("Alice")

    assert str(person) == "Person(name='Alice')"


def test_auto_attribs_collects_annotated_attributes():
    @attrs(auto_attribs=True)
    class Person:
        name: str
        age: int

    person = Person("Alice", 25)

    assert person.name == "Alice"
    assert person.age == 25


def test_kw_only_requires_keyword_arguments():
    @attrs(kw_only=True)
    class Person:
        name = __import__("attr").ib()
        age = __import__("attr").ib()

    person = Person(name="Alice", age=25)

    assert person.name == "Alice"
    assert person.age == 25

    with pytest.raises(TypeError):
        Person("Alice", 25)


def test_kw_only_can_be_disabled():
    @attrs(kw_only=False)
    class Person:
        name = __import__("attr").ib()

    person = Person("Alice")

    assert person.name == "Alice"


def test_cache_hash_can_be_enabled_for_frozen_class():
    @attrs(frozen=True, cache_hash=True)
    class Point:
        x = __import__("attr").ib()

    point = Point(10)

    assert hash(point) == hash(point)


def test_cache_hash_without_hashability_raises_type_error():
    with pytest.raises(TypeError, match="Invalid value for cache_hash"):
        @attrs(cache_hash=True, hash=False)
        class Person:
            name = __import__("attr").ib()


def test_cache_hash_without_init_raises_type_error():
    with pytest.raises(TypeError, match="cache_hash"):
        @attrs(frozen=True, cache_hash=True, init=False)
        class Person:
            name = __import__("attr").ib()


def test_auto_exc_creates_exception_class():
    @attrs(auto_exc=True)
    class CustomError(Exception):
        message = __import__("attr").ib()

    error = CustomError("failure")

    assert isinstance(error, Exception)
    assert error.message == "failure"


def test_auto_exc_does_not_add_ordering():
    @attrs(auto_exc=True, order=True)
    class CustomError(Exception):
        message = __import__("attr").ib()

    first = CustomError("first")
    second = CustomError("second")

    with pytest.raises(TypeError):
        first < second


def test_eq_can_be_disabled():
    @attrs(eq=False)
    class Person:
        name = __import__("attr").ib()

    first = Person("Alice")
    second = Person("Alice")

    assert first is not second
    assert first != second


def test_order_can_be_disabled():
    @attrs(order=False)
    class Number:
        value = __import__("attr").ib()

    with pytest.raises(TypeError):
        Number(1) < Number(2)


def test_unsafe_hash_overrides_hash_argument():
    @attrs(frozen=True, hash=False, unsafe_hash=True)
    class Point:
        x = __import__("attr").ib()

    assert isinstance(hash(Point(1)), int)


def test_invalid_hash_value_raises_type_error():
    with pytest.raises(TypeError, match="Invalid value for hash"):
        @attrs(hash="invalid")
        class Person:
            name = __import__("attr").ib()


def test_unsafe_hash_invalid_value_raises_type_error():
    with pytest.raises(TypeError, match="Invalid value for hash"):
        @attrs(unsafe_hash="invalid")
        class Person:
            name = __import__("attr").ib()


def test_unsafe_hash_takes_precedence_over_hash():
    @attrs(frozen=True, hash=False, unsafe_hash=True)
    class Point:
        x = __import__("attr").ib()

    point = Point(5)

    assert isinstance(hash(point), int)


def test_repr_ns_emits_deprecation_warning():
    with pytest.warns(DeprecationWarning, match="repr_ns"):
        @attrs(repr_ns="custom")
        class Person:
            name = __import__("attr").ib()


def test_these_argument_defines_attributes():
    @attrs(these={"name": __import__("attr").ib(), "age": __import__("attr").ib()})
    class Person:
        pass

    person = Person("Alice", 25)

    assert person.name == "Alice"
    assert person.age == 25


def test_these_argument_preserves_class_body_attributes():
    marker = object()

    @attrs(these={"name": __import__("attr").ib()})
    class Person:
        extra = marker

    assert Person.extra is marker


def test_init_false_adds_attrs_init():
    @attrs(init=False)
    class Person:
        name = __import__("attr").ib()

    person = Person.__new__(Person)
    person.__attrs_init__("Alice")

    assert person.name == "Alice"


def test_auto_detect_preserves_custom_init():
    @attrs(auto_detect=True)
    class Person:
        name = __import__("attr").ib()

        def __init__(self, name):
            self.name = name.upper()

    person = Person("alice")

    assert person.name == "ALICE"


def test_auto_detect_preserves_custom_repr():
    @attrs(auto_detect=True)
    class Person:
        name = __import__("attr").ib()

        def __repr__(self):
            return "CustomPerson"

    assert repr(Person("Alice")) == "CustomPerson"


def test_auto_detect_preserves_custom_equality():
    @attrs(auto_detect=True)
    class Person:
        name = __import__("attr").ib()

        def __eq__(self, other):
            return True

    assert Person("Alice") == Person("Bob")


def test_auto_detect_preserves_custom_setattr():
    @attrs(auto_detect=True)
    class Person:
        name = __import__("attr").ib()

        def __setattr__(self, name, value):
            object.__setattr__(self, name, value.upper() if isinstance(value, str) else value)

    person = Person("alice")

    assert person.name == "ALICE"


def test_frozen_with_custom_setattr_and_auto_detect_raises_value_error():
    with pytest.raises(ValueError, match="custom __setattr__"):
        @attrs(frozen=True, auto_detect=True)
        class Person:
            name = __import__("attr").ib()

            def __setattr__(self, name, value):
                object.__setattr__(self, name, value)


def test_field_transformer_is_called():
    import attr

    calls = []

    def transformer(cls, fields):
        calls.append(cls)
        return fields

    @attrs(field_transformer=transformer)
    class Person:
        name = attr.ib()

    assert calls == [Person]


def test_on_setattr_list_is_accepted():
    import attr

    def first(instance, attribute, value):
        return value.upper()

    @attrs(on_setattr=[first])
    class Person:
        name = attr.ib()

    person = Person("alice")
    person.name = "bob"

    assert person.name == "BOB"


def test_on_setattr_tuple_is_accepted():
    import attr

    def first(instance, attribute, value):
        return value.upper()

    @attrs(on_setattr=(first,))
    class Person:
        name = attr.ib()

    person = Person("alice")
    person.name = "bob"

    assert person.name == "BOB"


def test_on_setattr_none_does_not_add_hooks():
    import attr

    @attrs(on_setattr=None)
    class Person:
        name = attr.ib()

    person = Person("Alice")
    person.name = "Bob"

    assert person.name == "Bob"


def test_match_args_is_generated_by_default():
    @attrs
    class Point:
        x = __import__("attr").ib()
        y = __import__("attr").ib()

    assert Point.__match_args__ == ("x", "y")


def test_match_args_can_be_disabled():
    @attrs(match_args=False)
    class Point:
        x = __import__("attr").ib()
        y = __import__("attr").ib()

    assert "__match_args__" not in Point.__dict__


def test_collect_by_mro_can_be_enabled():
    import attr

    @attrs(collect_by_mro=True)
    class Base:
        first = attr.ib()

    @attrs
    class Child(Base):
        second = attr.ib()

    child = Child(1, 2)

    assert child.first == 1
    assert child.second == 2


def test_getstate_setstate_can_be_enabled():
    import pickle
    import attr

    @attrs(slots=True, getstate_setstate=True)
    class Person:
        name = attr.ib()

    person = Person("Alice")
    restored = pickle.loads(pickle.dumps(person))

    assert restored.name == "Alice"


def test_frozen_class_can_be_inherited():
    import attr

    @attrs(frozen=True)
    class Base:
        value = attr.ib()

    @attrs
    class Child(Base):
        extra = attr.ib()

    child = Child(1, 2)

    assert child.value == 1
    assert child.extra == 2

    with pytest.raises(AttributeError):
        child.value = 3


def test_inherited_fields_are_included_in_init():
    import attr

    @attrs
    class Base:
        first = attr.ib()

    @attrs
    class Child(Base):
        second = attr.ib()

    child = Child(1, 2)

    assert child.first == 1
    assert child.second == 2


def test_empty_class_can_be_decorated():
    @attrs
    class Empty:
        pass

    instance = Empty()

    assert isinstance(instance, Empty)


def test_decorated_class_remains_same_class_name():
    @attrs
    class Person:
        name = __import__("attr").ib()

    assert Person.__name__ == "Person"


def test_decorated_class_remains_subclass_of_object():
    @attrs
    class Person:
        name = __import__("attr").ib()

    assert issubclass(Person, object)


def test_custom_eq_and_order_can_be_used():
    @attrs(
        eq=lambda value: value.lower(),
        order=lambda value: value.lower(),
    )
    class Person:
        name = __import__("attr").ib()

    assert Person("alice") == Person("ALICE")
    assert Person("alice") < Person("bob")


def test_cmp_argument_can_enable_comparison():
    @attrs(cmp=True)
    class Number:
        value = __import__("attr").ib()

    assert Number(1) == Number(1)


def test_invalid_field_transformer_raises_error_when_building_class():
    with pytest.raises(TypeError):
        @attrs(field_transformer=42)
        class Person:
            name = __import__("attr").ib()


def test_decorator_returns_decorated_class():
    @attrs
    class Person:
        name = __import__("attr").ib()

    assert isinstance(Person, type)
    assert Person.__name__ == "Person"
