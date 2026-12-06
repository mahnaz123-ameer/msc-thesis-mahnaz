import warnings

import pytest
from pydantic import BaseModel

from fastapi._compat.shared import is_pydantic_v1_model_instance


def _v1():
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return pytest.importorskip("pydantic.v1")


class V2Model(BaseModel):
    name: str


def test_v1_instance_is_true():
    v1 = _v1()

    class V1Model(v1.BaseModel):
        name: str

    assert is_pydantic_v1_model_instance(V1Model(name="a")) is True


def test_v1_subclass_instance_is_true():
    v1 = _v1()

    class Parent(v1.BaseModel):
        a: int = 1

    class Child(Parent):
        b: int = 2

    assert is_pydantic_v1_model_instance(Child()) is True


def test_v1_class_is_false():
    v1 = _v1()

    class V1Model(v1.BaseModel):
        name: str

    assert is_pydantic_v1_model_instance(V1Model) is False


def test_v2_instance_is_false():
    assert is_pydantic_v1_model_instance(V2Model(name="a")) is False


def test_v2_class_is_false():
    assert is_pydantic_v1_model_instance(V2Model) is False


@pytest.mark.parametrize("value", [None, 0, 1.5, "text", b"bytes", [], {}, (), set(), object()])
def test_plain_values_are_false(value):
    assert is_pydantic_v1_model_instance(value) is False


def test_dict_looking_like_model_is_false():
    assert is_pydantic_v1_model_instance({"name": "a"}) is False


def test_returns_bool():
    assert isinstance(is_pydantic_v1_model_instance(None), bool)
