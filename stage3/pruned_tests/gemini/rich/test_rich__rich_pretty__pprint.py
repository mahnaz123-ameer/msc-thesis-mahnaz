import pytest
from rich.pretty import pprint
from rich.console import Console


def test_pprint_normal_case():
    # Test normal printing with a standard dictionary
    data = {"name": "Rich", "features": ["pretty", "console", "markup"]}
    # Should execute without errors
    pprint(data)


def test_pprint_with_custom_console():
    # Test providing a custom console capturing output
    console = Console(width=40, color_system=None)
    data = {"a": 1, "b": 2}
    pprint(data, console=console)


def test_pprint_edge_cases():
    # Test with various edge cases and parameters
    pprint(None)
    pprint(42)
    pprint("hello world", max_string=5)
    pprint([1, 2, 3, 4, 5], max_length=2)
    pprint({"nested": {"deep": [1, 2]}}, max_depth=1)
    pprint([1, [2, [3]]], indent_guides=False)
    pprint({"a": [1, 2]}, expand_all=True)


def test_pprint_invalid_arguments():
    # Passing unexpected or invalid types for optional keyword arguments
    # Depending on internal implementation, they might raise TypeError or handle gracefully.
    with pytest.raises(Exception):
        pprint("test", max_length="invalid")  # type: ignore

    with pytest.raises(Exception):
        pprint("test", max_depth="invalid")  # type: ignore
