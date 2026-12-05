import pytest
from pydantic._internal._type_refs import any_type_ref
from pydantic import BaseModel


class MyModel(BaseModel):
    x: int


class BadQualname:
    pass


def test_any_type_ref_builtin_and_generic():
    ref_int = any_type_ref(int)
    assert ref_int.startswith("builtins.int:")
    ref_list = any_type_ref(list[int])
    assert "builtins.list:" in ref_list
    assert "int:" in ref_list


def test_any_type_ref_model():
    ref = any_type_ref(MyModel)
    assert "MyModel" in ref


def test_any_type_ref_non_type_object():
    obj = object()
    ref = any_type_ref(obj)
    assert "<No __qualname__" in ref
