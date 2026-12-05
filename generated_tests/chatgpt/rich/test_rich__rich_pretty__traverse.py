from rich.pretty import traverse

from collections import namedtuple
from dataclasses import dataclass, field

import pytest


def test_traverse_none():
    node = traverse(None)
    assert node.value_repr == "None"


def test_traverse_boolean():
    assert traverse(True).value_repr == "True"
    assert traverse(False).value_repr == "False"


def test_traverse_integer():
    assert traverse(42).value_repr == "42"


def test_traverse_float():
    assert traverse(3.14).value_repr == "3.14"


def test_traverse_string():
    node = traverse("hello")
    assert node.value_repr == "'hello'"


def test_traverse_bytes():
    node = traverse(b"hello")
    assert node.value_repr == "b'hello'"


def test_traverse_empty_list():
    node = traverse([])
    assert node.empty == "[]"
    assert node.children == []


def test_traverse_empty_tuple():
    node = traverse(())
    assert node.empty == "()"
    assert node.children == []
    assert node.is_tuple is True


def test_traverse_empty_dict():
    node = traverse({})
    assert node.empty == "{}"
    assert node.children == []


def test_traverse_empty_set():
    node = traverse(set())
    assert node.empty == "set()"
    assert node.children == []


def test_traverse_list_children():
    node = traverse([1, "hello", None])
    assert len(node.children) == 3
    assert [child.value_repr for child in node.children] == [
        "1",
        "'hello'",
        "None",
    ]


def test_traverse_tuple_children():
    node = traverse((1, 2, 3))
    assert len(node.children) == 3
    assert [child.value_repr for child in node.children] == ["1", "2", "3"]
    assert node.is_tuple is True


def test_traverse_dictionary_children():
    node = traverse({"a": 1, "b": 2})
    assert len(node.children) == 2
    assert [child.key_repr for child in node.children] == ["'a'", "'b'"]
    assert [child.value_repr for child in node.children] == ["1", "2"]


def test_traverse_nested_containers():
    node = traverse([1, [2, 3], {"a": 4}])
    assert len(node.children) == 3
    assert len(node.children[1].children) == 2
    assert len(node.children[2].children) == 1


def test_traverse_max_length_list():
    node = traverse([1, 2, 3, 4], max_length=2)
    assert len(node.children) == 3
    assert [child.value_repr for child in node.children] == [
        "1",
        "2",
        "... +2",
    ]


def test_traverse_max_length_dictionary():
    node = traverse({"a": 1, "b": 2, "c": 3}, max_length=2)
    assert len(node.children) == 3
    assert [child.value_repr for child in node.children] == [
        "1",
        "2",
        "... +1",
    ]


def test_traverse_max_length_equal_to_container_length():
    node = traverse([1, 2, 3], max_length=3)
    assert len(node.children) == 3
    assert all(child.value_repr != "... +0" for child in node.children)


def test_traverse_max_length_larger_than_container():
    node = traverse([1, 2], max_length=5)
    assert len(node.children) == 2


def test_traverse_max_length_zero():
    node = traverse([1, 2, 3], max_length=0)
    assert len(node.children) == 1
    assert node.children[0].value_repr == "... +3"


def test_traverse_max_string():
    node = traverse("abcdefgh", max_string=4)
    assert node.value_repr == "'abcd'+4"


def test_traverse_max_string_bytes():
    node = traverse(b"abcdefgh", max_string=4)
    assert node.value_repr == "b'abcd'+4"


def test_traverse_max_string_equal_to_length():
    node = traverse("hello", max_string=5)
    assert node.value_repr == "'hello'"


def test_traverse_max_string_larger_than_length():
    node = traverse("hello", max_string=10)
    assert node.value_repr == "'hello'"


def test_traverse_max_string_zero():
    node = traverse("hello", max_string=0)
    assert node.value_repr == "''+5"


def test_traverse_max_depth_zero_list():
    node = traverse([1, 2], max_depth=0)
    assert node.value_repr == "[...]"


def test_traverse_max_depth_one():
    node = traverse([[1, 2], [3, 4]], max_depth=1)
    assert len(node.children) == 2
    assert [child.value_repr for child in node.children] == ["[...]", "[...]"]


def test_traverse_max_depth_nested():
    node = traverse([[[1]]], max_depth=2)
    assert node.children[0].children[0].value_repr == "[...]"


def test_traverse_max_depth_does_not_affect_scalars():
    node = traverse(123, max_depth=0)
    assert node.value_repr == "123"


def test_traverse_recursive_list():
    values = [1, 2]
    values.append(values)

    node = traverse(values)

    assert len(node.children) == 3
    assert node.children[2].value_repr == "..."


def test_traverse_recursive_dictionary():
    values = {}
    values["self"] = values

    node = traverse(values)

    assert len(node.children) == 1
    assert node.children[0].value_repr == "..."


def test_traverse_shared_non_recursive_object():
    shared = [1, 2]
    node = traverse([shared, shared])

    assert len(node.children) == 2
    assert len(node.children[0].children) == 2
    assert len(node.children[1].children) == 2


def test_traverse_object_with_failing_repr():
    class BadRepr:
        def __repr__(self):
            raise ValueError("cannot represent")

    node = traverse(BadRepr())
    assert node.value_repr == "<repr-error 'cannot represent'>"


def test_traverse_custom_rich_repr():
    class Example:
        def __rich_repr__(self):
            yield 1
            yield "hello"

    node = traverse(Example())

    assert node.open_brace == "Example("
    assert node.close_brace == ")"
    assert [child.value_repr for child in node.children] == ["1", "'hello'"]


def test_traverse_rich_repr_with_named_fields():
    class Example:
        def __rich_repr__(self):
            yield "name", "Alice"
            yield "age", 30

    node = traverse(Example())

    assert [child.key_repr for child in node.children] == ["name", "age"]
    assert [child.value_repr for child in node.children] == ["'Alice'", "30"]


def test_traverse_rich_repr_skips_default_values():
    class Example:
        def __rich_repr__(self):
            yield "enabled", True, True
            yield "count", 5, 0

    node = traverse(Example())

    assert len(node.children) == 1
    assert node.children[0].key_repr == "count"
    assert node.children[0].value_repr == "5"


def test_traverse_rich_repr_one_element_tuple():
    class Example:
        def __rich_repr__(self):
            yield ("value",)

    node = traverse(Example())

    assert len(node.children) == 1
    assert node.children[0].value_repr == "'value'"


def test_traverse_rich_repr_two_element_tuple():
    class Example:
        def __rich_repr__(self):
            yield ("value", 10)

    node = traverse(Example())

    assert len(node.children) == 1
    assert node.children[0].key_repr == "value"
    assert node.children[0].value_repr == "10"


def test_traverse_rich_repr_empty():
    class Example:
        def __rich_repr__(self):
            return iter(())

    node = traverse(Example())
    assert node.value_repr == "Example()"
    assert node.children == []


def test_traverse_rich_repr_raising_exception_falls_back_to_repr():
    class Example:
        def __rich_repr__(self):
            raise RuntimeError("failed")

    node = traverse(Example())
    assert node.value_repr == repr(Example())


def test_traverse_dataclass():
    @dataclass
    class Person:
        name: str
        age: int

    node = traverse(Person("Alice", 30))

    assert node.open_brace == "Person("
    assert node.close_brace == ")"
    assert [child.key_repr for child in node.children] == ["name", "age"]
    assert [child.value_repr for child in node.children] == ["'Alice'", "30"]


def test_traverse_dataclass_max_depth():
    @dataclass
    class Person:
        name: str

    node = traverse(Person("Alice"), max_depth=0)
    assert node.value_repr == "Person(...)"


def test_traverse_dataclass_ignores_non_repr_fields():
    @dataclass
    class Example:
        visible: int
        hidden: int = field(repr=False)

    node = traverse(Example(1, 2))

    assert len(node.children) == 1
    assert node.children[0].key_repr == "visible"


def test_traverse_namedtuple():
    Point = namedtuple("Point", ["x", "y"])
    node = traverse(Point(1, 2))

    assert node.open_brace == "Point("
    assert node.close_brace == ")"
    assert [child.key_repr for child in node.children] == ["x", "y"]
    assert [child.value_repr for child in node.children] == ["1", "2"]
    assert node.is_namedtuple is True


def test_traverse_namedtuple_max_depth():
    Point = namedtuple("Point", ["x", "y"])
    node = traverse(Point(1, 2), max_depth=0)

    assert node.value_repr == "Point(...)"


def test_traverse_invalid_max_length_type():
    with pytest.raises(TypeError):
        traverse([1, 2, 3], max_length="2")


def test_traverse_invalid_max_string_type():
    with pytest.raises(TypeError):
        traverse("hello", max_string="2")


def test_traverse_invalid_max_depth_type():
    with pytest.raises(TypeError):
        traverse([1, 2], max_depth="1")


def test_traverse_negative_max_length():
    node = traverse([1, 2, 3], max_length=-1)
    assert len(node.children) == 1
    assert node.children[0].value_repr == "... +4"


def test_traverse_negative_max_string():
    node = traverse("hello", max_string=-1)
    assert node.value_repr == "''+6"


def test_traverse_negative_max_depth():
    node = traverse([1, 2], max_depth=-1)
    assert node.value_repr == "[...]"
