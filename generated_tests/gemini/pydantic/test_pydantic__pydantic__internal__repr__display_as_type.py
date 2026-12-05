from typing import ForwardRef, Literal, Union
import pytest
from pydantic._internal._repr import display_as_type


def sample_fn():
    pass


class Custom:
    pass


def test_display_as_type_builtins_and_functions():
    assert display_as_type(int) == "int"
    assert display_as_type(sample_fn) == "sample_fn"
    assert display_as_type(...) == "..."
    assert display_as_type(42) == "int"


def test_display_as_type_generics_unions_literals():
    assert display_as_type(list[int]) == "list[int]"
    assert display_as_type(Union[int, str]) == "Union[int, str]"
    assert display_as_type(int | str) == "Union[int, str]"
    assert display_as_type(Literal["a", 1]) == "Literal['a', 1]"


def test_display_as_type_forward_ref_and_class():
    assert display_as_type(ForwardRef("MyType")) == "ForwardRef('MyType')"
    assert "Custom" in display_as_type(Custom)
