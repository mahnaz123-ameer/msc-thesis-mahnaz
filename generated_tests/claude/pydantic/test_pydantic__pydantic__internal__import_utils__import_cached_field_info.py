import pytest

from pydantic._internal._import_utils import import_cached_field_info


def test_returns_a_class():
    assert isinstance(import_cached_field_info(), type)


def test_returns_field_info():
    from pydantic.fields import FieldInfo

    assert import_cached_field_info() is FieldInfo


def test_class_name_is_field_info():
    assert import_cached_field_info().__name__ == "FieldInfo"


def test_repeated_calls_return_same_object():
    assert import_cached_field_info() is import_cached_field_info()


def test_field_function_returns_instance_of_result():
    from pydantic import Field

    assert isinstance(Field(default=1), import_cached_field_info())


def test_works_after_cache_clear():
    first = import_cached_field_info()
    import_cached_field_info.cache_clear()
    assert import_cached_field_info() is first


def test_arguments_raise_type_error():
    with pytest.raises(TypeError):
        import_cached_field_info(1)
