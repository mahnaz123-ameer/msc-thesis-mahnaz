import warnings

import pytest
from pydantic import BaseModel

from fastapi._compat.shared import is_pydantic_v1_model_class


def _v1():
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return pytest.importorskip("pydantic.v1")


class V2Model(BaseModel):
    name: str


def test_v1_model_subclass_is_true():
    v1 = _v1()

    class V1Model(v1.BaseModel):
        name: str

    assert is_pydantic_v1_model_class(V1Model) is True


def test_v1_base_model_itself_is_true():
    v1 = _v1()
    assert is_pydantic_v1_model_class(v1.BaseModel) is True


def test_nested_v1_subclass_is_true():
    v1 = _v1()

    class Parent(v1.BaseModel):
        a: int

    class Child(Parent):
        b: int

    assert is_pydantic_v1_model_class(Child) is True


def test_v2_model_class_is_false():
    assert is_pydantic_v1_model_class(V2Model) is False


def test_v2_base_model_is_false():
    assert is_pydantic_v1_model_class(BaseModel) is False


def test_v1_instance_is_false():
    v1 = _v1()

    class V1Model(v1.BaseModel):
        name: str

    assert is_pydantic_v1_model_class(V1Model(name="x")) is False


@pytest.mark.parametrize("cls", [int, str, dict, list, object, type])
def test_builtin_types_are_false(cls):
    assert is_pydantic_v1_model_class(cls) is False


def test_plain_class_is_false():
    class Plain:
        pass

    assert is_pydantic_v1_model_class(Plain) is False


@pytest.mark.parametrize("value", [None, 1, "BaseModel", [], {}])
def test_non_class_values_are_false(value):
    assert is_pydantic_v1_model_class(value) is False


def test_generic_alias_is_false():
    assert is_pydantic_v1_model_class(list[int]) is False


def test_returns_bool():
    assert isinstance(is_pydantic_v1_model_class(int), bool)
