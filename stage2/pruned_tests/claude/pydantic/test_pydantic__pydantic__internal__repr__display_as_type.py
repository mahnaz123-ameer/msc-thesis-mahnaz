import typing
from typing import Any, Dict, ForwardRef, List, Literal, Optional, Union

import pytest

from pydantic._internal._repr import display_as_type


def test_builtin_class():
    assert display_as_type(int) == "int"
    assert display_as_type(str) == "str"


def test_custom_class():
    class Foo:
        pass

    assert display_as_type(Foo).endswith("Foo")


def test_function_name():
    def my_func():
        pass

    assert display_as_type(my_func) == "my_func"


def test_builtin_function_name():
    assert display_as_type(len) == "len"


def test_ellipsis():
    assert display_as_type(...) == "..."


def test_forward_ref():
    assert display_as_type(ForwardRef("Foo")) == str(ForwardRef("Foo"))


def test_instance_uses_class():
    assert display_as_type(42) == "int"
    assert display_as_type("abc") == "str"


def test_none_instance():
    assert display_as_type(None) == "NoneType"


def test_builtin_generic_list():
    assert display_as_type(list[int]) == "list[int]"


def test_builtin_generic_dict():
    assert display_as_type(dict[str, int]) == "dict[str, int]"


def test_typing_list():
    assert display_as_type(List[int]) == "List[int]"


def test_typing_dict():
    assert display_as_type(Dict[str, int]) == "Dict[str, int]"


def test_union():
    assert display_as_type(Union[int, str]) == "Union[int, str]"


def test_pep604_union():
    assert display_as_type(int | str) == "Union[int, str]"


def test_optional():
    assert display_as_type(Optional[int]) == "Union[int, NoneType]"


def test_literal():
    assert display_as_type(Literal["a", 1]) == "Literal['a', 1]"


def test_nested_generic():
    assert display_as_type(list[dict[str, int]]) == "list[dict[str, int]]"


def test_any():
    assert display_as_type(Any) == "Any"


def test_tuple_ellipsis():
    assert display_as_type(tuple[int, ...]) == "tuple[int, ...]"


def test_returns_str_type():
    assert isinstance(display_as_type(float), str)
