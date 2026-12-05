import inspect
from typing import Any

import pytest

from attr._make import pipe


def test_pipe_with_no_converters_returns_identity():
    converter = pipe()

    assert converter(42) == 42
    assert converter("hello") == "hello"
    assert converter(None) is None


def test_pipe_with_one_converter():
    converter = pipe(lambda value: value * 2)

    assert converter(5) == 10


def test_pipe_with_multiple_converters():
    converter = pipe(
        lambda value: value + 2,
        lambda value: value * 3,
        lambda value: str(value),
    )

    assert converter(4) == "18"


def test_pipe_applies_converters_in_order():
    calls = []

    def first(value):
        calls.append(("first", value))
        return value + 1

    def second(value):
        calls.append(("second", value))
        return value * 2

    converter = pipe(first, second)

    assert converter(3) == 8
    assert calls == [("first", 3), ("second", 4)]


def test_pipe_returns_result_of_last_converter():
    converter = pipe(
        lambda value: value + 10,
        lambda value: value * 2,
        lambda value: value - 5,
    )

    assert converter(5) == 25


def test_pipe_passes_none_between_converters():
    converter = pipe(
        lambda value: None,
        lambda value: "received None" if value is None else "unexpected",
    )

    assert converter("input") == "received None"


def test_pipe_supports_converters_returning_none():
    converter = pipe(lambda value: None)

    assert converter("input") is None


def test_pipe_supports_different_input_and_output_types():
    converter = pipe(
        lambda value: str(value),
        lambda value: len(value),
        lambda value: value > 2,
    )

    assert converter(1234) is True


def test_pipe_supports_builtin_callables():
    converter = pipe(str, len)

    assert converter(12345) == 5


def test_pipe_supports_callable_objects():
    class Multiplier:
        def __init__(self, factor):
            self.factor = factor

        def __call__(self, value):
            return value * self.factor

    converter = pipe(Multiplier(2), Multiplier(3))

    assert converter(4) == 24


def test_pipe_supports_bound_methods():
    class Converter:
        def add_prefix(self, value):
            return "prefix-" + value

        def uppercase(self, value):
            return value.upper()

    obj = Converter()
    converter = pipe(obj.add_prefix, obj.uppercase)

    assert converter("hello") == "PREFIX-HELLO"


def test_pipe_does_not_call_later_converters_if_one_raises():
    calls = []

    def first(value):
        calls.append("first")
        raise ValueError("conversion failed")

    def second(value):
        calls.append("second")
        return value

    converter = pipe(first, second)

    with pytest.raises(ValueError, match="conversion failed"):
        converter(10)

    assert calls == ["first"]


def test_pipe_propagates_type_error_from_converter():
    converter = pipe(lambda value: value + 1)

    with pytest.raises(TypeError):
        converter("not a number")


def test_pipe_propagates_custom_exception_from_converter():
    class ConversionError(Exception):
        pass

    def fail(value):
        raise ConversionError("invalid value")

    converter = pipe(fail)

    with pytest.raises(ConversionError, match="invalid value"):
        converter(10)


def test_pipe_does_not_modify_original_input_when_converters_are_pure():
    original = [1, 2, 3]
    converter = pipe(
        lambda value: value + [4],
        lambda value: tuple(value),
    )

    result = converter(original)

    assert result == (1, 2, 3, 4)
    assert original == [1, 2, 3]


def test_pipe_supports_mutating_converters():
    def append_value(value):
        value.append(4)
        return value

    converter = pipe(append_value, lambda value: len(value))
    values = [1, 2, 3]

    assert converter(values) == 4
    assert values == [1, 2, 3, 4]


def test_pipe_is_reusable():
    converter = pipe(lambda value: value + 1, lambda value: value * 2)

    assert converter(1) == 4
    assert converter(5) == 12
    assert converter(10) == 22


def test_pipe_returns_a_callable():
    converter = pipe(lambda value: value)

    assert callable(converter)


def test_pipe_without_converters_has_identity_annotations():
    converter = pipe()
    annotations = inspect.signature(converter).parameters["val"].annotation

    assert annotations is not inspect.Parameter.empty
    assert inspect.signature(converter).return_annotation is not inspect.Signature.empty


def test_pipe_with_unannotated_converters_has_no_inferred_annotations():
    converter = pipe(lambda value: value + 1)

    annotations = inspect.signature(converter).parameters["val"].annotation
    return_annotation = inspect.signature(converter).return_annotation

    assert annotations is inspect.Parameter.empty
    assert return_annotation is inspect.Signature.empty


def test_pipe_infers_input_annotation_from_first_converter():
    def first(value: int):
        return str(value)

    def second(value):
        return value.upper()

    converter = pipe(first, second)

    assert inspect.signature(converter).parameters["val"].annotation is int


def test_pipe_infers_return_annotation_from_last_converter():
    def first(value):
        return str(value)

    def last(value) -> bool:
        return bool(value)

    converter = pipe(first, last)

    assert inspect.signature(converter).return_annotation is bool


def test_pipe_infers_annotations_from_first_and_last_converters():
    def first(value: int):
        return str(value)

    def last(value) -> float:
        return float(value)

    converter = pipe(first, last)
    signature = inspect.signature(converter)

    assert signature.parameters["val"].annotation is int
    assert signature.return_annotation is float


def test_pipe_does_not_infer_annotations_from_middle_converters():
    def first(value: int):
        return str(value)

    def middle(value) -> bytes:
        return value.encode()

    def last(value) -> float:
        return float(value)

    converter = pipe(first, middle, last)
    signature = inspect.signature(converter)

    assert signature.parameters["val"].annotation is int
    assert signature.return_annotation is float


def test_pipe_supports_any_as_an_annotation():
    def first(value: Any) -> Any:
        return value

    converter = pipe(first)
    signature = inspect.signature(converter)

    assert signature.parameters["val"].annotation is Any
    assert signature.return_annotation is Any


def test_pipe_with_converter_instance_passes_instance_and_field():
    from attr import Converter

    calls = []

    def convert(value, instance, field):
        calls.append((value, instance, field))
        return value * 2

    converter = Converter(convert)
    piped = pipe(converter)

    instance = object()
    field = object()

    assert piped(5, instance, field) == 10
    assert calls == [(5, instance, field)]


def test_pipe_with_converter_instance_returns_converter_instance():
    from attr import Converter

    converter = pipe(Converter(lambda value, instance, field: value))

    assert isinstance(converter, Converter)


def test_pipe_with_multiple_converter_instances():
    from attr import Converter

    calls = []

    def first(value, instance, field):
        calls.append(("first", value, instance, field))
        return value + 1

    def second(value, instance, field):
        calls.append(("second", value, instance, field))
        return value * 2

    piped = pipe(Converter(first), Converter(second))
    instance = object()
    field = object()

    assert piped(3, instance, field) == 8
    assert calls == [
        ("first", 3, instance, field),
        ("second", 4, instance, field),
    ]


def test_pipe_with_mixed_converter_instances_and_functions():
    from attr import Converter

    calls = []

    def converter_instance(value, instance, field):
        calls.append(("instance", value))
        return value + 2

    def normal_converter(value):
        calls.append(("normal", value))
        return value * 3

    piped = pipe(Converter(converter_instance), normal_converter)
    instance = object()
    field = object()

    assert piped(4, instance, field) == 18
    assert calls == [("instance", 4), ("normal", 6)]


def test_pipe_with_normal_function_before_converter_instance():
    from attr import Converter

    calls = []

    def normal_converter(value):
        calls.append(("normal", value))
        return value + 1

    def converter_instance(value, instance, field):
        calls.append(("instance", value, instance, field))
        return value * 2

    piped = pipe(normal_converter, Converter(converter_instance))
    instance = object()
    field = object()

    assert piped(4, instance, field) == 10
    assert calls == [
        ("normal", 4),
        ("instance", 5, instance, field),
    ]


def test_pipe_converter_instance_receives_none_instance_and_field():
    from attr import Converter

    calls = []

    def convert(value, instance, field):
        calls.append((instance, field))
        return value

    piped = pipe(Converter(convert))

    assert piped(10, None, None) == 10
    assert calls == [(None, None)]


def test_pipe_with_converter_instance_propagates_exception():
    from attr import Converter

    def fail(value, instance, field):
        raise ValueError("converter failed")

    piped = pipe(Converter(fail))

    with pytest.raises(ValueError, match="converter failed"):
        piped(10, object(), object())


def test_pipe_with_converter_instance_and_normal_converter_preserves_order():
    from attr import Converter

    calls = []

    def first(value, instance, field):
        calls.append("first")
        return value + 1

    def second(value):
        calls.append("second")
        return value * 2

    piped = pipe(Converter(first), second)

    assert piped(5, object(), object()) == 12
    assert calls == ["first", "second"]


def test_pipe_with_only_normal_converters_accepts_one_argument():
    converter = pipe(lambda value: value + 1, lambda value: value * 2)

    assert converter(3) == 8


def test_pipe_with_converter_instance_requires_instance_and_field_arguments():
    from attr import Converter

    piped = pipe(Converter(lambda value, instance, field: value))

    with pytest.raises(TypeError):
        piped(10)


def test_pipe_with_converter_instance_rejects_missing_field_argument():
    from attr import Converter

    piped = pipe(Converter(lambda value, instance, field: value))

    with pytest.raises(TypeError):
        piped(10, object())


def test_pipe_with_converter_instance_rejects_extra_arguments():
    from attr import Converter

    piped = pipe(Converter(lambda value, instance, field: value))

    with pytest.raises(TypeError):
        piped(10, object(), object(), object())


def test_pipe_does_not_mutate_converter_sequence():
    from attr import Converter

    first = lambda value: value + 1
    second = Converter(lambda value, instance, field: value * 2)

    piped = pipe(first, second)

    assert callable(piped)
    assert piped(3, object(), object()) == 8


def test_pipe_with_converter_instance_and_empty_result():
    from attr import Converter

    piped = pipe(Converter(lambda value, instance, field: ""))

    assert piped("input", None, None) == ""


def test_pipe_with_many_converters():
    converters = [lambda value, n=n: value + n for n in range(1, 11)]
    piped = pipe(*converters)

    assert piped(0) == 55


def test_pipe_with_lambda_returning_same_value():
    converter = pipe(lambda value: value, lambda value: value)

    assert converter("unchanged") == "unchanged"


def test_pipe_with_callable_that_returns_false():
    converter = pipe(lambda value: False, lambda value: not value)

    assert converter("input") is True


def test_pipe_with_callable_that_returns_zero():
    converter = pipe(lambda value: 0, lambda value: value + 10)

    assert converter("input") == 10
