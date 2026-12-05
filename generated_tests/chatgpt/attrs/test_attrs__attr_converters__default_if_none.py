import pytest

from attr.converters import default_if_none


def test_default_if_none_returns_default_for_none():
    converter = default_if_none(default=10)

    assert converter(None) == 10


def test_default_if_none_preserves_non_none_value():
    converter = default_if_none(default=10)

    assert converter(5) == 5


def test_default_if_none_preserves_zero():
    converter = default_if_none(default=10)

    assert converter(0) == 0


def test_default_if_none_preserves_false():
    converter = default_if_none(default=True)

    assert converter(False) is False


def test_default_if_none_preserves_empty_string():
    converter = default_if_none(default="default")

    assert converter("") == ""


def test_default_if_none_preserves_empty_list():
    converter = default_if_none(default=[1, 2])

    assert converter([]) == []


def test_default_if_none_preserves_empty_dictionary():
    converter = default_if_none(default={"key": "value"})

    assert converter({}) == {}


def test_default_if_none_with_string_default():
    converter = default_if_none(default="fallback")

    assert converter(None) == "fallback"


def test_default_if_none_with_list_default():
    default = [1, 2, 3]
    converter = default_if_none(default=default)

    assert converter(None) is default


def test_default_if_none_with_dictionary_default():
    default = {"name": "Alice"}
    converter = default_if_none(default=default)

    assert converter(None) is default


def test_default_if_none_with_none_as_default():
    converter = default_if_none(default=None)

    assert converter(None) is None
    assert converter(5) == 5


def test_default_if_none_with_factory():
    converter = default_if_none(factory=lambda: 42)

    assert converter(None) == 42


def test_default_if_none_factory_is_not_called_for_non_none():
    calls = []

    def factory():
        calls.append(True)
        return 42

    converter = default_if_none(factory=factory)

    assert converter(10) == 10
    assert calls == []


def test_default_if_none_factory_is_called_for_none():
    calls = []

    def factory():
        calls.append(True)
        return 42

    converter = default_if_none(factory=factory)

    assert converter(None) == 42
    assert calls == [True]


def test_default_if_none_factory_called_each_time():
    calls = []

    def factory():
        calls.append(len(calls) + 1)
        return len(calls)

    converter = default_if_none(factory=factory)

    assert converter(None) == 1
    assert converter(None) == 2
    assert len(calls) == 2


def test_default_if_none_factory_returns_none():
    converter = default_if_none(factory=lambda: None)

    assert converter(None) is None


def test_default_if_none_factory_returns_mutable_object():
    converter = default_if_none(factory=list)

    first = converter(None)
    second = converter(None)

    assert first == []
    assert second == []
    assert first is not second


def test_default_if_none_factory_with_non_none_value():
    converter = default_if_none(factory=lambda: "fallback")

    assert converter("original") == "original"


def test_default_if_none_factory_with_zero_argument_callable():
    converter = default_if_none(factory=lambda: 100)

    assert converter(None) == 100


def test_default_if_none_factory_exception_propagates():
    def factory():
        raise RuntimeError("factory failed")

    converter = default_if_none(factory=factory)

    with pytest.raises(RuntimeError, match="factory failed"):
        converter(None)


def test_default_if_none_factory_invalid_callable_signature():
    def factory(value):
        return value

    converter = default_if_none(factory=factory)

    with pytest.raises(TypeError):
        converter(None)


def test_default_if_none_requires_default_or_factory():
    with pytest.raises(TypeError, match="Must pass either `default` or `factory`."):
        default_if_none()


def test_default_if_none_rejects_both_default_and_factory():
    with pytest.raises(
        TypeError,
        match="Must pass either `default` or `factory` but not both.",
    ):
        default_if_none(default=10, factory=lambda: 20)


def test_default_if_none_rejects_factory_with_takes_self():
    from attr import Factory

    with pytest.raises(ValueError, match="`takes_self` is not supported"):
        default_if_none(default=Factory(list, takes_self=True))


def test_default_if_none_accepts_factory_instance():
    from attr import Factory

    converter = default_if_none(default=Factory(list))

    result = converter(None)

    assert result == []
    assert isinstance(result, list)


def test_default_if_none_factory_instance_creates_new_values():
    from attr import Factory

    converter = default_if_none(default=Factory(dict))

    first = converter(None)
    second = converter(None)

    assert first == {}
    assert second == {}
    assert first is not second


def test_default_if_none_factory_instance_preserves_non_none_value():
    from attr import Factory

    converter = default_if_none(default=Factory(list))

    value = [1, 2]

    assert converter(value) is value


def test_default_if_none_accepts_callable_returning_tuple():
    converter = default_if_none(factory=lambda: (1, 2, 3))

    assert converter(None) == (1, 2, 3)


def test_default_if_none_accepts_callable_returning_string():
    converter = default_if_none(factory=lambda: "generated")

    assert converter(None) == "generated"


def test_default_if_none_accepts_callable_object():
    class CustomFactory:
        def __call__(self):
            return "custom"

    converter = default_if_none(factory=CustomFactory())

    assert converter(None) == "custom"


def test_default_if_none_default_value_is_preserved_by_identity():
    default = object()
    converter = default_if_none(default=default)

    assert converter(None) is default


def test_default_if_none_does_not_modify_input():
    value = [1, 2, 3]
    converter = default_if_none(default=[])

    result = converter(value)

    assert result is value
    assert value == [1, 2, 3]


def test_default_if_none_returns_callable_converter():
    converter = default_if_none(default=10)

    assert callable(converter)


def test_default_if_none_converter_handles_multiple_values():
    converter = default_if_none(default="fallback")

    assert converter(None) == "fallback"
    assert converter(1) == 1
    assert converter("hello") == "hello"
    assert converter(False) is False
