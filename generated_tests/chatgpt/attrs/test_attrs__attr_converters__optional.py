import pytest

from attr.converters import optional


def test_optional_returns_none_for_none():
    converter = optional(int)

    assert converter(None) is None


def test_optional_applies_converter_to_integer():
    converter = optional(int)

    assert converter("123") == 123


def test_optional_applies_converter_to_float():
    converter = optional(float)

    assert converter("3.14") == 3.14


def test_optional_applies_converter_to_string():
    converter = optional(str)

    assert converter(123) == "123"


def test_optional_preserves_converted_value():
    converter = optional(int)

    assert converter(42) == 42


def test_optional_preserves_zero():
    converter = optional(int)

    assert converter(0) == 0


def test_optional_preserves_false():
    converter = optional(bool)

    assert converter(False) is False


def test_optional_preserves_empty_string():
    converter = optional(str)

    assert converter("") == ""


def test_optional_preserves_empty_list():
    converter = optional(list)

    assert converter([]) == []


def test_optional_handles_multiple_none_values():
    converter = optional(int)

    assert converter(None) is None
    assert converter(None) is None


def test_optional_handles_multiple_non_none_values():
    converter = optional(int)

    assert converter("1") == 1
    assert converter("2") == 2
    assert converter("3") == 3


def test_optional_uses_custom_converter():
    def double(value):
        return value * 2

    converter = optional(double)

    assert converter(5) == 10
    assert converter(None) is None


def test_optional_custom_converter_is_not_called_for_none():
    calls = []

    def custom_converter(value):
        calls.append(value)
        return value.upper()

    converter = optional(custom_converter)

    assert converter(None) is None
    assert calls == []


def test_optional_custom_converter_is_called_for_non_none():
    calls = []

    def custom_converter(value):
        calls.append(value)
        return value.upper()

    converter = optional(custom_converter)

    assert converter("hello") == "HELLO"
    assert calls == ["hello"]


def test_optional_propagates_converter_exception():
    def failing_converter(value):
        raise ValueError("conversion failed")

    converter = optional(failing_converter)

    with pytest.raises(ValueError, match="conversion failed"):
        converter("invalid")


def test_optional_propagates_type_error():
    converter = optional(int)

    with pytest.raises(ValueError):
        converter("not-a-number")


def test_optional_with_converter_returning_none():
    converter = optional(lambda value: None)

    assert converter("anything") is None
    assert converter(None) is None


def test_optional_with_callable_object():
    class CustomConverter:
        def __call__(self, value):
            return value * 3

    converter = optional(CustomConverter())

    assert converter(4) == 12
    assert converter(None) is None


def test_optional_returns_callable():
    converter = optional(int)

    assert callable(converter)


def test_optional_preserves_original_object_for_identity_converter():
    value = object()
    converter = optional(lambda item: item)

    assert converter(value) is value


def test_optional_with_list_converter():
    converter = optional(list)

    assert converter("abc") == ["a", "b", "c"]
    assert converter(None) is None


def test_optional_with_dict_converter():
    converter = optional(dict)

    assert converter([("a", 1)]) == {"a": 1}
    assert converter(None) is None


def test_optional_with_invalid_converter():
    with pytest.raises(TypeError):
        optional(None)


def test_optional_with_non_callable_converter():
    with pytest.raises(TypeError):
        converter = optional(42)
        converter("value")


def test_optional_with_converter_requiring_multiple_arguments():
    def custom_converter(value, extra):
        return value + extra

    converter = optional(custom_converter)

    with pytest.raises(TypeError):
        converter(5)


def test_optional_with_converter_requiring_keyword_arguments():
    def custom_converter(value, *, multiplier):
        return value * multiplier

    converter = optional(custom_converter)

    with pytest.raises(TypeError):
        converter(5)


def test_optional_converter_preserves_annotations():
    def custom_converter(value: int) -> str:
        return str(value)

    converter = optional(custom_converter)

    assert converter.__annotations__["val"] == int | None
    assert converter.__annotations__["return"] == str | None


def test_optional_with_converter_without_annotations():
    converter = optional(lambda value: value)

    assert converter(10) == 10
    assert converter(None) is None


def test_optional_with_annotated_converter():
    def custom_converter(value: float) -> float:
        return value * 2

    converter = optional(custom_converter)

    assert converter(2.5) == 5.0
    assert converter(None) is None


def test_optional_with_attrs_converter_receives_instance_and_field():
    from attr.converters import Converter

    received = []

    def custom_converter(value, instance, field):
        received.append((value, instance, field))
        return value * 2

    wrapped = Converter(
        custom_converter,
        takes_self=True,
        takes_field=True,
    )
    converter = optional(wrapped)

    instance = object()
    field = object()

    assert converter(5, instance, field) == 10
    assert received == [(5, instance, field)]


def test_optional_attrs_converter_returns_none_without_calling_wrapped_converter():
    from attr.converters import Converter

    calls = []

    def custom_converter(value, instance, field):
        calls.append(value)
        return value * 2

    wrapped = Converter(
        custom_converter,
        takes_self=True,
        takes_field=True,
    )
    converter = optional(wrapped)

    assert converter(None, object(), object()) is None
    assert calls == []


def test_optional_attrs_converter_passes_none_instance_and_field():
    from attr.converters import Converter

    received = []

    def custom_converter(value, instance, field):
        received.append((value, instance, field))
        return value

    wrapped = Converter(
        custom_converter,
        takes_self=True,
        takes_field=True,
    )
    converter = optional(wrapped)

    assert converter(10, None, None) == 10
    assert received == [(10, None, None)]


def test_optional_attrs_converter_is_converter_instance():
    from attr.converters import Converter

    wrapped = Converter(
        lambda value, instance, field: value,
        takes_self=True,
        takes_field=True,
    )

    converter = optional(wrapped)

    assert isinstance(converter, Converter)


def test_optional_attrs_converter_handles_repeated_calls():
    from attr.converters import Converter

    wrapped = Converter(
        lambda value, instance, field: value + 1,
        takes_self=True,
        takes_field=True,
    )
    converter = optional(wrapped)

    assert converter(1, None, None) == 2
    assert converter(None, None, None) is None
    assert converter(5, None, None) == 6


def test_optional_with_converter_that_returns_mutable_objects():
    converter = optional(lambda value: [value])

    assert converter(1) == [1]
    assert converter(None) is None


def test_optional_with_converter_that_changes_input_type():
    converter = optional(lambda value: str(value))

    assert converter(123) == "123"
    assert converter(None) is None
