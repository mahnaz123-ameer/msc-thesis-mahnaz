import pytest

from rich.pretty import pretty_repr


def test_short_list():
    assert pretty_repr([1, 2, 3]) == "[1, 2, 3]"


def test_short_dict():
    assert pretty_repr({"a": 1}) == "{'a': 1}"


def test_string():
    assert pretty_repr("hello") == "'hello'"


def test_none():
    assert pretty_repr(None) == "None"


def test_integer():
    assert pretty_repr(42) == "42"


def test_empty_containers():
    assert pretty_repr([]) == "[]"
    assert pretty_repr({}) == "{}"


def test_single_element_tuple():
    assert pretty_repr((1,)) == "(1,)"


def test_narrow_width_expands_list():
    assert pretty_repr([1, 2, 3], max_width=5) == "[\n    1,\n    2,\n    3\n]"


def test_custom_indent_size():
    assert pretty_repr([1, 2, 3], max_width=5, indent_size=2) == "[\n  1,\n  2,\n  3\n]"


def test_expand_all():
    assert pretty_repr([1, 2], expand_all=True) == "[\n    1,\n    2\n]"


def test_nested_dict_expanded():
    result = pretty_repr({"a": [1, 2]}, expand_all=True)
    assert result == "{\n    'a': [\n        1,\n        2\n    ]\n}"


def test_max_length():
    assert pretty_repr([1, 2, 3, 4, 5], max_length=2) == "[1, 2, ... +3]"


def test_max_string():
    assert pretty_repr("abcdefgh", max_string=3) == "'abc'+5"


def test_max_depth():
    assert pretty_repr({"a": {"b": {"c": 1}}}, max_depth=1) == "{'a': {...}}"


def test_custom_object_uses_repr():
    class Thing:
        def __repr__(self):
            return "Thing()"

    assert pretty_repr(Thing()) == "Thing()"


def test_result_lines_fit_width():
    data = {"key_%d" % i: list(range(5)) for i in range(10)}
    result = pretty_repr(data, max_width=40)
    assert all(len(line) <= 40 for line in result.splitlines())


def test_options_must_be_keyword():
    with pytest.raises(TypeError):
        pretty_repr([1], 10)
