from collections import Counter, defaultdict, deque, namedtuple
from dataclasses import dataclass, field
from types import MappingProxyType

import pytest

from rich.pretty import traverse


@pytest.mark.parametrize("value", [1, 1.5, True, None, "hello", b"data"])
def test_scalar_uses_repr(value):
    node = traverse(value)
    assert node.value_repr == repr(value)
    assert node.last is True


def test_list_builds_child_nodes():
    node = traverse([1, 2, 3])
    assert str(node) == "[1, 2, 3]"
    assert [child.value_repr for child in node.children] == ["1", "2", "3"]
    assert [child.last for child in node.children] == [False, False, True]


def test_nested_dict():
    assert str(traverse({"a": [1, 2], "b": {}})) == "{'a': [1, 2], 'b': {}}"


@pytest.mark.parametrize(
    "value, expected",
    [
        ([], "[]"),
        ({}, "{}"),
        ((), "()"),
        (set(), "set()"),
        (frozenset(), "frozenset()"),
    ],
)
def test_empty_containers(value, expected):
    assert str(traverse(value)) == expected


def test_single_item_tuple_has_trailing_comma():
    node = traverse((1,))
    assert node.is_tuple is True
    assert str(node) == "(1,)"


@pytest.mark.parametrize(
    "value",
    [
        {1},
        frozenset({1}),
        deque([1, 2]),
        defaultdict(int, {"a": 1}),
        Counter({"a": 2}),
        MappingProxyType({"a": 1}),
    ],
)
def test_standard_containers_match_repr(value):
    assert str(traverse(value)) == repr(value)


def test_list_subclass_with_custom_repr():
    class CustomList(list):
        def __repr__(self):
            return "custom-list"

    assert str(traverse(CustomList([1]))) == "custom-list"


def test_max_length_abbreviates_list():
    assert str(traverse([1, 2, 3, 4], max_length=2)) == "[1, 2, ... +2]"


def test_max_length_abbreviates_dict():
    assert str(traverse({"a": 1, "b": 2}, max_length=1)) == "{'a': 1, ... +1}"


def test_max_length_zero():
    assert str(traverse([1, 2], max_length=0)) == "[... +2]"


def test_max_length_equal_to_size_does_not_abbreviate():
    assert str(traverse([1, 2], max_length=2)) == "[1, 2]"


def test_max_string_truncates_string():
    assert traverse("abcdefgh", max_string=3).value_repr == "'abc'+5"


def test_max_string_truncates_bytes():
    assert traverse(b"abcdefgh", max_string=3).value_repr == "b'abc'+5"


def test_max_string_equal_to_length_does_not_truncate():
    assert traverse("abc", max_string=3).value_repr == "'abc'"


def test_max_string_zero():
    assert traverse("abc", max_string=0).value_repr == "''+3"


def test_max_string_truncates_dict_keys_and_values():
    node = traverse({"abcd": "efgh"}, max_string=2)
    assert str(node) == "{'ab'+2: 'ef'+2}"


def test_max_depth_zero_abbreviates_root():
    assert str(traverse([1, 2], max_depth=0)) == "[...]"


def test_max_depth_one_abbreviates_nested_container():
    assert str(traverse([1, [2]], max_depth=1)) == "[1, [...]]"


def test_negative_max_depth_abbreviates_root():
    assert str(traverse({"a": 1}, max_depth=-1)) == "{...}"


def test_recursive_list():
    value = []
    value.append(value)
    assert str(traverse(value)) == "[...]"


def test_recursive_dict():
    value = {}
    value["self"] = value
    assert str(traverse(value)) == "{'self': ...}"


def test_shared_reference_is_not_treated_as_recursion():
    shared = [1]
    assert str(traverse([shared, shared])) == "[[1], [1]]"


def test_dataclass():
    @dataclass
    class Item:
        name: str
        count: int
        hidden: int = field(default=0, repr=False)

    assert str(traverse(Item("a", 2))) == "Item(name='a', count=2)"


def test_empty_dataclass():
    @dataclass
    class Empty:
        pass

    assert str(traverse(Empty())) == "Empty()"


def test_dataclass_at_max_depth():
    @dataclass
    class Item:
        value: int

    assert str(traverse(Item(1), max_depth=0)) == "Item(...)"


def test_dataclass_with_custom_repr():
    @dataclass
    class Item:
        value: int

        def __repr__(self):
            return "custom-item"

    assert str(traverse(Item(1))) == "custom-item"


def test_namedtuple():
    Point = namedtuple("Point", ["x", "y"])
    node = traverse(Point(1, 2))
    assert node.is_namedtuple is True
    assert node.is_tuple is False
    assert str(node) == "Point(x=1, y=2)"


def test_namedtuple_at_max_depth():
    Point = namedtuple("Point", ["x"])
    assert str(traverse(Point(1), max_depth=0)) == "Point(...)"


def test_rich_repr_arguments_and_defaults():
    class Item:
        def __rich_repr__(self):
            yield 1
            yield (2,)
            yield "name", "a"
            yield "skipped", 0, 0
            yield "shown", 3, 0

    assert str(traverse(Item())) == "Item(1, 2, name='a', shown=3)"


def test_empty_rich_repr():
    class Item:
        def __rich_repr__(self):
            return []

    assert str(traverse(Item())) == "Item()"


def test_angular_rich_repr():
    class Item:
        def __rich_repr__(self):
            yield 1
            yield "b", 2

        __rich_repr__.angular = True

    assert str(traverse(Item())) == "<Item 1 b=2>"
    assert str(traverse(Item(), max_depth=0)) == "<Item...>"


def test_rich_repr_at_max_depth():
    class Item:
        def __rich_repr__(self):
            yield 1

    assert str(traverse(Item(), max_depth=0)) == "Item(...)"


def test_failing_rich_repr_call_falls_back_to_repr():
    class Item:
        def __rich_repr__(self):
            raise RuntimeError("boom")

        def __repr__(self):
            return "fallback"

    assert str(traverse(Item())) == "fallback"


def test_error_during_rich_repr_iteration_propagates():
    class Item:
        def __rich_repr__(self):
            yield 1
            raise RuntimeError("boom")

    with pytest.raises(RuntimeError, match="boom"):
        traverse(Item())


def test_class_with_rich_repr_uses_class_repr():
    class Item:
        def __rich_repr__(self):
            yield 1

    assert traverse(Item).value_repr == repr(Item)


def test_object_faking_attributes_uses_repr():
    class Fake:
        def __getattr__(self, name):
            return lambda: [1]

        def __repr__(self):
            return "fake"

    assert str(traverse(Fake())) == "fake"


def test_repr_error_is_captured():
    class Broken:
        def __repr__(self):
            raise ValueError("boom")

    assert traverse(Broken()).value_repr == "<repr-error 'boom'>"


def test_input_is_not_mutated():
    value = {"a": [1, 2, 3]}
    traverse(value, max_length=1, max_depth=1)
    assert value == {"a": [1, 2, 3]}


def test_negative_max_length_raises_value_error():
    with pytest.raises(ValueError):
        traverse([1], max_length=-1)


def test_invalid_max_length_type_raises_error():
    with pytest.raises((TypeError, ValueError)):
        traverse([1], max_length="1")


def test_invalid_max_string_type_raises_type_error():
    with pytest.raises(TypeError):
        traverse("abc", max_string="1")


def test_invalid_max_depth_type_raises_type_error():
    with pytest.raises(TypeError):
        traverse([1], max_depth="1")


def test_missing_object_raises_type_error():
    with pytest.raises(TypeError):
        traverse()
