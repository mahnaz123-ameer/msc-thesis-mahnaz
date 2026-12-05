import warnings
import pytest
from fastapi._compat.shared import is_pydantic_v1_model_instance

def test_pydantic_v1_model_instance_normal():
    try:
        from pydantic import v1
    except ImportError:
        pytest.skip("Pydantic v1 is not available in this environment")

    class MyV1Model(v1.BaseModel):
        name: str

    instance = MyV1Model(name="test")
    assert is_pydantic_v1_model_instance(instance) is True

def test_pydantic_v2_model_instance_or_builtin_types():
    # Regular built-in types should definitely return False
    assert is_pydantic_v1_model_instance(None) is False
    assert is_pydantic_v1_model_instance("string") is False
    assert is_pydantic_v1_model_instance(123) is False
    assert is_pydantic_v1_model_instance({}) is False
    assert is_pydantic_v1_model_instance([]) is False

    # If Pydantic v2 is present, v2 models should not be considered v1 instances
    try:
        import pydantic
        if pydantic.__version__.startswith("2."):
            class MyV2Model(pydantic.BaseModel):
                name: str
            
            instance_v2 = MyV2Model(name="test")
            assert is_pydantic_v1_model_instance(instance_v2) is False
    except ImportError:
        pass

def test_pydantic_v1_class_itself():
    try:
        from pydantic import v1
    except ImportError:
        pytest.skip("Pydantic v1 is not available in this environment")

    class MyV1Model(v1.BaseModel):
        name: str

    # Passing the class instead of an instance should return False for isinstance check
    assert is_pydantic_v1_model_instance(MyV1Model) is False

def test_arbitrary_class_instance():
    class DummyClass:
        pass

    assert is_pydantic_v1_model_instance(DummyClass()) is False
