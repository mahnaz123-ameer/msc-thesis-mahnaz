import pytest
from pydantic._internal._generics import recursively_defined_type_refs, _generic_recursion_cache


def test_recursively_defined_type_refs_empty():
    # When no recursion cache is set, it should return an empty set
    _generic_recursion_cache.set(set())
    result = recursively_defined_type_refs()
    assert result == set()
    
    # Also test when token/context has None or empty default behavior
    _generic_recursion_cache.set(set())
    assert recursively_defined_type_refs() == set()


def test_recursively_defined_type_refs_with_items():
    # Populate the recursion cache with some mock type references
    mock_refs = {"TypeA", "TypeB", "TypeC"}
    _generic_recursion_cache.set(mock_refs)
    
    result = recursively_defined_type_refs()
    assert result == mock_refs
    
    # Ensure it returns a copy, preventing modification of the internal cache
    result.add("TypeD")
    assert "TypeD" not in recursively_defined_type_refs()


def test_recursively_defined_type_refs_immutability():
    mock_refs = {"Parent"}
    _generic_recursion_cache.set(mock_refs)
    
    first_call = recursively_defined_type_refs()
    second_call = recursively_defined_type_refs()
    
    # They should be equal in content
    assert first_call == second_call
    # But they should be distinct object instances (copies)
    assert first_call is not second_call
