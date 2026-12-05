import pytest

from pydantic._internal._fields import pydantic_general_metadata


def test_returns_object_with_given_attributes():
    meta = pydantic_general_metadata(foo=1, bar="baz")
    assert meta.foo == 1
    assert meta.bar == "baz"


def test_vars_contains_exactly_the_metadata():
    meta = pydantic_general_metadata(a=1, b=2)
    assert vars(meta) == {"a": 1, "b": 2}


def test_no_metadata_gives_empty_object():
    meta = pydantic_general_metadata()
    assert vars(meta) == {}


def test_missing_attribute_raises_attribute_error():
    meta = pydantic_general_metadata(a=1)
    with pytest.raises(AttributeError):
        meta.not_there


def test_values_are_stored_by_reference():
    value = [1, 2, 3]
    meta = pydantic_general_metadata(items=value)
    assert meta.items is value


def test_none_value_is_allowed():
    meta = pydantic_general_metadata(x=None)
    assert meta.x is None


def test_each_call_returns_new_instance():
    first = pydantic_general_metadata(a=1)
    second = pydantic_general_metadata(a=1)
    assert first is not second


def test_instances_share_the_same_class():
    first = pydantic_general_metadata(a=1)
    second = pydantic_general_metadata(b=2)
    assert type(first) is type(second)


def test_result_is_base_metadata_subclass():
    meta = pydantic_general_metadata(a=1)
    assert any(cls.__name__ == "BaseMetadata" for cls in type(meta).__mro__)


def test_positional_arguments_raise_type_error():
    with pytest.raises(TypeError):
        pydantic_general_metadata({"a": 1})
