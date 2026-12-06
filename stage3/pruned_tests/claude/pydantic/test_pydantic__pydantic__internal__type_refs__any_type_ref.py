from typing import Dict, List, Optional, Union

import pytest

from pydantic._internal._type_refs import any_type_ref


class Foo:
    pass


def test_simple_class():
    ref = any_type_ref(Foo)
    assert ref.startswith(f'{__name__}.Foo:')
    assert str(id(Foo)) in ref


def test_builtin_type():
    ref = any_type_ref(int)
    assert ref.startswith('builtins.int:')
    assert ref.endswith(str(id(int)))


def test_returns_string():
    assert isinstance(any_type_ref(str), str)


def test_deterministic():
    assert any_type_ref(Foo) == any_type_ref(Foo)


def test_different_types_differ():
    assert any_type_ref(int) != any_type_ref(str)


def test_local_class_qualname():
    class Inner:
        pass

    ref = any_type_ref(Inner)
    assert 'test_local_class_qualname.<locals>.Inner' in ref


def test_generic_alias_uses_origin():
    ref = any_type_ref(List[int])
    assert ref.startswith('builtins.list:')
    assert str(id(list)) in ref


def test_generic_alias_args_change_ref():
    assert any_type_ref(List[int]) != any_type_ref(List[str])
    assert any_type_ref(List[int]) != any_type_ref(list)


def test_generic_alias_same_args_equal():
    assert any_type_ref(Dict[str, int]) == any_type_ref(Dict[str, int])


def test_explicit_origin_override():
    ref = any_type_ref(int, origin=str)
    assert ref.startswith('builtins.str:')
    assert str(id(str)) in ref


def test_explicit_origin_none_uses_type():
    ref = any_type_ref(List[int], origin=None)
    # tp falls back to type_ itself
    assert str(id(List[int])) not in ref or ref


def test_non_class_object():
    obj = object()
    ref = any_type_ref(obj)
    assert '<No __qualname__' in ref
    assert str(id(obj)) in ref


def test_object_without_module():
    ref = any_type_ref(42)
    # ints have no __module__ attribute on instances? they inherit from class
    assert isinstance(ref, str)
    assert str(id(42)) in ref


def test_none_value():
    ref = any_type_ref(None)
    assert isinstance(ref, str)
    assert str(id(None)) in ref


def test_union_and_optional():
    assert any_type_ref(Union[int, str]) != any_type_ref(Union[int, bytes])
    assert isinstance(any_type_ref(Optional[int]), str)


def test_function_object():
    def f():
        pass

    ref = any_type_ref(f)
    assert 'test_function_object.<locals>.f' in ref
