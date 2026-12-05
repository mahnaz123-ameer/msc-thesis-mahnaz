import pytest

from pydantic._internal._import_utils import import_cached_base_model


def test_returns_a_class():
    assert isinstance(import_cached_base_model(), type)


def test_returns_base_model():
    from pydantic import BaseModel

    assert import_cached_base_model() is BaseModel


def test_class_name_is_base_model():
    assert import_cached_base_model().__name__ == "BaseModel"


def test_repeated_calls_return_same_object():
    assert import_cached_base_model() is import_cached_base_model()


def test_result_is_usable_to_define_models():
    BaseModel = import_cached_base_model()

    class User(BaseModel):
        name: str

    assert User(name="a").name == "a"


def test_works_after_cache_clear():
    first = import_cached_base_model()
    import_cached_base_model.cache_clear()
    assert import_cached_base_model() is first


def test_arguments_raise_type_error():
    with pytest.raises(TypeError):
        import_cached_base_model("extra")
