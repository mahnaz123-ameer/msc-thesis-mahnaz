import pytest
from rich.pretty import pretty_repr


def test_pretty_repr_basic_types():
    assert pretty_repr(123) == "123"
    assert pretty_repr("hello") == "'hello'"
    assert pretty_repr(True) == "True"
    assert pretty_repr(None) == "None"


def test_pretty_repr_collections():
    data = [1, 2, 3, {"a": 1, "b": 2}]
    result = pretty_repr(data, max_width=40)
    assert isinstance(result, str)
    assert "1" in result
    assert "a" in result


def test_pretty_repr_max_width():
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    # Small width forces multiline expansion
    narrow_result = pretty_repr(data, max_width=10)
    # Large width keeps it on a single line
    wide_result = pretty_repr(data, max_width=100)

    assert "\n" in narrow_result
    assert "\n" not in wide_result


def test_pretty_repr_indent_size():
    data = {"key": [1, 2]}
    result_indent_2 = pretty_repr(data, max_width=1, indent_size=2, expand_all=True)
    result_indent_4 = pretty_repr(data, max_width=1, indent_size=4, expand_all=True)

    # Check that indentation difference is reflected in the output
    assert "  key" in result_indent_2
    assert "    key" in result_indent_4


def test_pretty_repr_max_length():
    data = [1, 2, 3, 4, 5]
    result = pretty_repr(data, max_length=2, max_width=10)
    assert "..." in result


def test_pretty_repr_max_string():
    long_string = "a" * 100
    result = pretty_repr(long_string, max_string=10)
    assert len(result) < 50
    assert "..." in result


def test_pretty_repr_max_depth():
    nested = {1: {2: {3: {4: 5}}}}
    result = pretty_repr(nested, max_depth=2, max_width=10, expand_all=True)
    assert "..." in result


def test_pretty_repr_expand_all():
    data = [1, 2, 3]
    # Normally a small list fits in 80 chars, but expand_all forces multiline
    result = pretty_repr(data, max_width=80, expand_all=True)
    assert "\n" in result


def test_pretty_repr_invalid_or_edge_inputs():
    # Edge case: empty containers
    assert pretty_repr([]) == "[]"
    assert pretty_repr({}) == "{}"
    assert pretty_repr(()) == "()"

    # Edge case: custom objects
    class Dummy:
        def __repr__(self):
            return "Dummy()"

    dummy = Dummy()
    assert pretty_repr(dummy) == "Dummy()"
