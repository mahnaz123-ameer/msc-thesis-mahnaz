import pytest

from attr._make import make_class


def test_make_class_with_list_of_attributes():
    cls = make_class("Person", ["name", "age"])

    person = cls(name="Alice", age=30)

    assert cls.__name__ == "Person"
    assert person.name == "Alice"
    assert person.age == 30


def test_make_class_with_empty_attribute_list():
    cls = make_class("Empty", [])

    instance = cls()

    assert cls.__name__ == "Empty"
    assert isinstance(instance, cls)


def test_make_class_with_tuple_of_attributes():
    cls = make_class("Point", ("x", "y"))

    point = cls(x=10, y=20)

    assert point.x == 10
    assert point.y == 20


def test_make_class_with_dict_of_attributes():
    import attr

    cls = make_class(
        "Person",
        {
            "name": attr.ib(default="Alice"),
            "age": attr.ib(default=25),
        },
    )

    person = cls()

    assert person.name == "Alice"
    assert person.age == 25


def test_make_class_with_dict_preserves_attribute_order():
    import attr

    cls = make_class(
        "Record",
        {
            "third": attr.ib(),
            "first": attr.ib(),
            "second": attr.ib(),
        },
    )

    assert [a.name for a in attr.fields(cls)] == [
        "third",
        "first",
        "second",
    ]


def test_make_class_with_list_preserves_attribute_order():
    import attr

    cls = make_class("Record", ["third", "first", "second"])

    assert [a.name for a in attr.fields(cls)] == [
        "third",
        "first",
        "second",
    ]


def test_make_class_with_custom_base_class():
    class Base:
        def greet(self):
            return "hello"

    cls = make_class("Child", ["name"], bases=(Base,))
    instance = cls(name="Alice")

    assert isinstance(instance, Base)
    assert instance.greet() == "hello"
    assert instance.name == "Alice"


def test_make_class_with_multiple_base_classes():
    class FirstBase:
        def first(self):
            return 1

    class SecondBase:
        def second(self):
            return 2

    cls = make_class(
        "Combined",
        ["value"],
        bases=(FirstBase, SecondBase),
    )

    instance = cls(value=10)

    assert instance.first() == 1
    assert instance.second() == 2
    assert instance.value == 10


def test_make_class_with_class_body():
    cls = make_class(
        "Person",
        ["name"],
        class_body={
            "category": "human",
            "greet": lambda self: f"Hello, {self.name}",
        },
    )

    person = cls(name="Alice")

    assert person.category == "human"
    assert person.greet() == "Hello, Alice"


def test_class_body_can_define_methods():
    def describe(self):
        return f"Value: {self.value}"

    cls = make_class(
        "Item",
        ["value"],
        class_body={"describe": describe},
    )

    assert cls(value=42).describe() == "Value: 42"


def test_class_body_can_define_class_attributes():
    cls = make_class(
        "Settings",
        [],
        class_body={"enabled": True, "limit": 10},
    )

    assert cls.enabled is True
    assert cls.limit == 10


def test_class_body_none_is_supported():
    cls = make_class("Simple", ["value"], class_body=None)

    assert cls(value=5).value == 5


def test_class_body_is_combined_with_attrs_special_methods():
    def post_init(self):
        self.initialized = True

    cls = make_class(
        "Item",
        {"value": __import__("attr").ib()},
        class_body={"__attrs_post_init__": post_init},
    )

    instance = cls(value=10)

    assert instance.initialized is True


def test_custom_pre_init_is_called():
    calls = []

    def pre_init(self):
        calls.append("pre")

    cls = make_class(
        "Item",
        {
            "__attrs_pre_init__": pre_init,
            "value": __import__("attr").ib(),
        },
    )

    cls(value=10)

    assert calls == ["pre"]


def test_custom_post_init_is_called():
    calls = []

    def post_init(self):
        calls.append(self.value)

    cls = make_class(
        "Item",
        {
            "value": __import__("attr").ib(),
            "__attrs_post_init__": post_init,
        },
    )

    cls(value=15)

    assert calls == [15]


def test_custom_init_is_used():
    def custom_init(self, value):
        self.value = value * 2

    cls = make_class(
        "Item",
        {
            "value": __import__("attr").ib(),
            "__init__": custom_init,
        },
    )

    instance = cls(value=5)

    assert instance.value == 10


def test_special_methods_are_removed_from_attribute_definitions():
    import attr

    cls = make_class(
        "Item",
        {
            "value": attr.ib(),
            "__attrs_post_init__": lambda self: None,
        },
    )

    assert [a.name for a in attr.fields(cls)] == ["value"]


def test_unicode_class_name_is_normalized():
    cls = make_class("\u212Alass", ["value"])

    assert cls.__name__ == "Klass"
    assert cls(value=1).value == 1


def test_class_name_is_preserved_when_already_normalized():
    cls = make_class("NormalName", [])

    assert cls.__name__ == "NormalName"


def test_class_module_is_set():
    cls = make_class("GeneratedClass", [])

    assert cls.__module__ == __name__


def test_generated_class_has_attrs_metadata():
    import attr

    cls = make_class("Item", ["value"])

    assert attr.has(cls)
    assert attr.fields(cls).value.name == "value"


def test_generated_instance_has_equality():
    cls = make_class("Item", ["value"])

    assert cls(value=10) == cls(value=10)
    assert cls(value=10) != cls(value=20)


def test_generated_instance_has_repr():
    cls = make_class("Item", ["value"])

    assert repr(cls(value=10)) == "Item(value=10)"


def test_generated_class_with_slots():
    cls = make_class("Slotted", ["value"], slots=True)

    instance = cls(value=10)

    assert instance.value == 10
    with pytest.raises(AttributeError):
        instance.extra = 20


def test_generated_class_with_frozen_true():
    cls = make_class("Frozen", ["value"], frozen=True)

    instance = cls(value=10)

    with pytest.raises((AttributeError, TypeError)):
        instance.value = 20


def test_generated_class_with_kw_only_true():
    cls = make_class("KeywordOnly", ["value"], kw_only=True)

    instance = cls(value=10)

    assert instance.value == 10

    with pytest.raises(TypeError):
        cls(10)


def test_generated_class_with_ordering_enabled():
    cls = make_class("Ordered", ["value"], order=True)

    assert cls(value=1) < cls(value=2)
    assert cls(value=2) > cls(value=1)
    assert cls(value=1) <= cls(value=1)
    assert cls(value=2) >= cls(value=2)


def test_generated_class_with_equality_disabled():
    cls = make_class("NoEquality", ["value"], eq=False)

    first = cls(value=10)
    second = cls(value=10)

    assert first is not second
    assert first != second


def test_generated_class_with_cmp_false():
    cls = make_class("NoComparison", ["value"], cmp=False)

    first = cls(value=10)
    second = cls(value=10)

    assert first is not second
    assert first != second


def test_cmp_true_enables_equality_and_ordering():
    cls = make_class("Comparable", ["value"], cmp=True)

    assert cls(value=1) == cls(value=1)
    assert cls(value=1) < cls(value=2)


def test_explicit_eq_and_order_arguments_are_supported():
    cls = make_class(
        "Comparable",
        ["value"],
        eq=True,
        order=True,
    )

    assert cls(value=1) == cls(value=1)
    assert cls(value=1) < cls(value=2)


def test_cmp_argument_is_removed_before_attrs_decorator():
    cls = make_class("Comparable", ["value"], cmp=True)

    assert cls(value=1) == cls(value=1)


def test_required_attribute_missing_raises_type_error():
    cls = make_class("Item", ["value"])

    with pytest.raises(TypeError):
        cls()


def test_unknown_keyword_argument_raises_type_error():
    cls = make_class("Item", ["value"])

    with pytest.raises(TypeError):
        cls(value=1, unknown=2)


def test_duplicate_attribute_names_in_list():
    cls = make_class("Duplicate", ["value", "value"])

    instance = cls(value=10)

    assert instance.value == 10


def test_invalid_attrs_type_raises_type_error():
    with pytest.raises(
        TypeError,
        match="attrs argument must be a dict or a list.",
    ):
        make_class("Invalid", "value")


@pytest.mark.parametrize(
    "attrs",
    [
        None,
        10,
        1.5,
        object(),
        set(),
    ],
)
def test_unsupported_attrs_types_raise_type_error(attrs):
    with pytest.raises(
        TypeError,
        match="attrs argument must be a dict or a list.",
    ):
        make_class("Invalid", attrs)


def test_invalid_bases_type_raises_type_error():
    with pytest.raises(TypeError):
        make_class("Invalid", ["value"], bases=object)


def test_non_class_base_raises_type_error():
    with pytest.raises(TypeError):
        make_class("Invalid", ["value"], bases=(object(),))


def test_invalid_class_body_type_raises_type_error():
    with pytest.raises((TypeError, ValueError)):
        make_class("Invalid", ["value"], class_body="not a dictionary")


def test_invalid_attribute_definition_raises_error():
    with pytest.raises((TypeError, AttributeError)):
        make_class("Invalid", {"value": object()})


def test_invalid_attribute_argument_is_rejected():
    with pytest.raises(TypeError):
        make_class("Invalid", ["value"], unknown_argument=True)


def test_custom_attribute_default_is_used():
    import attr

    cls = make_class(
        "Item",
        {"value": attr.ib(default=100)},
    )

    assert cls().value == 100


def test_attribute_factory_is_used():
    import attr

    cls = make_class(
        "Item",
        {"items": attr.ib(factory=list)},
    )

    first = cls()
    second = cls()

    assert first.items == []
    assert second.items == []
    assert first.items is not second.items


def test_attribute_converter_is_applied():
    import attr

    cls = make_class(
        "Item",
        {"value": attr.ib(converter=int)},
    )

    assert cls(value="42").value == 42


def test_attribute_validator_is_applied():
    import attr

    def positive(instance, attribute, value):
        if value <= 0:
            raise ValueError("value must be positive")

    cls = make_class(
        "Item",
        {"value": attr.ib(validator=positive)},
    )

    assert cls(value=5).value == 5

    with pytest.raises(ValueError, match="value must be positive"):
        cls(value=-1)


def test_annotations_are_added_for_typed_attributes():
    import attr

    cls = make_class(
        "Typed",
        {"value": attr.ib(type=int)},
    )

    assert cls.__annotations__ == {"value": int}


def test_attributes_without_types_are_not_added_to_annotations():
    import attr

    cls = make_class(
        "Untyped",
        {"value": attr.ib()},
    )

    assert cls.__annotations__ == {}


def test_annotations_only_include_attributes_with_types():
    import attr

    cls = make_class(
        "Mixed",
        {
            "number": attr.ib(type=int),
            "text": attr.ib(type=str),
            "other": attr.ib(),
        },
    )

    assert cls.__annotations__ == {
        "number": int,
        "text": str,
    }


def test_class_body_attribute_is_available_on_generated_class():
    cls = make_class(
        "Item",
        ["value"],
        class_body={"description": "generated"},
    )

    assert cls.description == "generated"


def test_class_body_method_can_access_generated_attributes():
    cls = make_class(
        "Item",
        ["value"],
        class_body={
            "double": lambda self: self.value * 2,
        },
    )

    assert cls(value=7).double() == 14


def test_attributes_are_independent_between_generated_classes():
    first_cls = make_class("First", ["value"])
    second_cls = make_class("Second", ["value"])

    first = first_cls(value=1)
    second = second_cls(value=1)

    assert first != second
    assert first_cls is not second_cls


def test_generated_class_is_subclass_of_object_by_default():
    cls = make_class("DefaultBase", [])

    assert cls.__bases__ == (object,)


def test_class_body_does_not_mutate_original_class_body():
    body = {"category": "example"}

    make_class("Item", [], class_body=body)

    assert body == {"category": "example"}


def test_class_body_can_override_inherited_class_attribute():
    class Base:
        category = "base"

    cls = make_class(
        "Child",
        [],
        bases=(Base,),
        class_body={"category": "child"},
    )

    assert cls.category == "child"


def test_class_body_special_init_is_used_in_preference_to_generated_init():
    def custom_init(self, value):
        self.value = value + 1

    cls = make_class(
        "Item",
        ["value"],
        class_body={"__init__": custom_init},
    )

    instance = cls(10)

    assert instance.value == 11


def test_dict_attribute_mapping_is_consumed_for_special_methods():
    import attr

    definitions = {
        "value": attr.ib(),
        "__attrs_post_init__": lambda self: setattr(self, "ready", True),
    }

    cls = make_class("Item", definitions)

    assert "value" in definitions
    assert "__attrs_post_init__" not in definitions
    assert cls(value=1).ready is True
