import warnings
import pytest
from fastapi._compat.shared import is_pydantic_v1_model_class

try:
    from pydantic import v1 as pydantic_v1
    HAS_PYDANTIC_V1 = True
except ImportError:
    HAS_PYDANTIC_V1 = False

try:
    from pydantic import BaseModel as PydanticV2BaseModel
    HAS_PYDANTIC_V2 = True
except ImportError:
    HAS_Pydantic_V2 = False


@pytest.mark.skipif(not HAS_PYDANTIC_V1, reason="Pydantic v1 is not available")
def test_is_pydantic_v1_model_class_with_v1_model():
    class MyV1Model(pydantic_v1.BaseModel):
        x: int

    assert is_pydantic_v1_model_class(MyV1Model) is True


@pytest.mark.skipif(not HAS_PYDANTIC_V1, reason="Pydantic v1 is not available")
def test_is_pydantic_v1_model_class_with_v1_model_instance():
    class MyV1Model(pydantic_v1.BaseModel):
        x: int

    instance = MyV1Model(x=1)
    # issubclass typically expects a class, but lenient_issubclass handles non-classes or instances gracefully
    assert is_pydantic_v1_model_class(instance) is False


@pytest.mark.skipif(not HAS_PYDANTIC_V2, reason="Pydantic v2 is not available")
def test_is_pydantic_v1_model_class_with_v2_model():
    class MyV2Model(PydanticV2BaseModel):
        x: int

    assert is_pydantic_v1_model_class(MyV2Model) is False


def test_is_pydantic_v1_model_class_with_builtin_types():
    assert is_pydantic_v1_model_class(int) is False
    assert is_pydantic_v1_model_class(str) is False
    assert is_pydantic_v1_model_class(dict) is False
    assert is_pydantic_v1_model_class(list) is False


def test_is_pydantic_v1_model_class_with_random_class():
    class RandomClass:
        pass

    assert is_pydantic_v1_model_class(RandomClass) is False


def test_is_pydantic_v1_model_class_with_none():
    assert is_pydantic_v1_model_class(None) is False


def test_is_pydantic_v1_model_class_with_primitives():
    assert is_pydantic_v1_model_class(123) is False
    assert is_pydantic_v1_model_class("string") is False
