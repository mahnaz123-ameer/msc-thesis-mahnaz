import pytest

import pydantic._internal._generics as generics_module
from pydantic._internal._generics import recursively_defined_type_refs


def test_returns_empty_set_outside_recursion():
    assert recursively_defined_type_refs() == set()


def test_returns_a_set():
    assert isinstance(recursively_defined_type_refs(), set)


def test_returns_new_set_each_call():
    assert recursively_defined_type_refs() is not recursively_defined_type_refs()


def test_returns_contents_of_recursion_cache():
    token = generics_module._generic_recursion_cache.set({"ref_a", "ref_b"})
    try:
        assert recursively_defined_type_refs() == {"ref_a", "ref_b"}
    finally:
        generics_module._generic_recursion_cache.reset(token)


def test_returned_set_is_a_copy():
    visited = {"ref_a"}
    token = generics_module._generic_recursion_cache.set(visited)
    try:
        result = recursively_defined_type_refs()
        assert result is not visited
        result.add("ref_new")
        assert visited == {"ref_a"}
    finally:
        generics_module._generic_recursion_cache.reset(token)


def test_empty_cache_returns_empty_set():
    token = generics_module._generic_recursion_cache.set(set())
    try:
        assert recursively_defined_type_refs() == set()
    finally:
        generics_module._generic_recursion_cache.reset(token)


def test_cache_restored_after_reset():
    token = generics_module._generic_recursion_cache.set({"x"})
    generics_module._generic_recursion_cache.reset(token)
    assert recursively_defined_type_refs() == set()


def test_arguments_raise_type_error():
    with pytest.raises(TypeError):
        recursively_defined_type_refs("unexpected")
