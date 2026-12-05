from collections import namedtuple
from dataclasses import dataclass
import pytest

from rich.pretty import Node, traverse


@dataclass
class SampleData:
    name: str
    count: int = 1


SampleNamedTuple = namedtuple("SampleNamedTuple", ["x", "y"])


class CustomRichRepr:
    def __rich_repr__(self):
        yield "value", 42
        yield "ignored", None, None


def test_traverse_primitives_and_containers():
    int_node = traverse(123)
    assert isinstance(int_node, Node)
    assert int_node.value_repr == "123"
    assert int_node.is_tuple is False

    list_node = traverse([1, 2, 3])
    assert list_node.open_brace == "["
    assert list_node.close_brace == "]"
    assert len(list_node.children) == 3
    assert [c.value_repr for c in list_node.children] == ["1", "2", "3"]

    dict_node = traverse({"a": 1})
    assert dict_node.open_brace == "{"
    assert len(dict_node.children) == 1
    assert dict_node.children[0].key_repr == "'a'"


def test_traverse_dataclass_namedtuple_and_rich_repr():
    dc_node = traverse(SampleData(name="item", count=3))
    assert dc_node.open_brace == "SampleData("
    assert len(dc_node.children) == 2

    nt_node = traverse(SampleNamedTuple(10, 20))
    assert nt_node.open_brace == "SampleNamedTuple("
    assert nt_node.is_namedtuple is True

    rr_node = traverse(CustomRichRepr())
    assert rr_node.open_brace == "CustomRichRepr("
    assert len(rr_node.children) == 1
    assert rr_node.children[0].key_repr == "value"


def test_traverse_max_length_max_string_and_max_depth():
    long_list_node = traverse([1, 2, 3, 4, 5], max_length=2)
    assert len(long_list_node.children) == 3
    assert long_list_node.children[-1].value_repr == "... +3"

    long_str_node = traverse("abcdefghij", max_string=4)
    assert long_str_node.value_repr == "'abcd'+6"

    deep_node = traverse({"nested": {"deep": 1}}, max_depth=1)
    assert deep_node.children[0].value_repr == "{...}"


def test_traverse_cyclic_reference_and_empty_containers_edge_cases():
    cyclic: list[object] = []
    cyclic.append(cyclic)
    cyclic_node = traverse(cyclic)
    assert cyclic_node.children[0].value_repr == "..."

    empty_list = traverse([])
    assert empty_list.empty == "[]"
    assert empty_list.children == []


def test_traverse_broken_repr_object_and_invalid_constraints():
    class BrokenRepr:
        def __repr__(self) -> str:
            raise RuntimeError("boom")

    broken_node = traverse(BrokenRepr())
    assert broken_node.value_repr is not None
    assert "<repr-error" in broken_node.value_repr

    with pytest.raises(TypeError):
        traverse("hello", max_string="not-an-int")  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        traverse([1, 2], max_length="not-an-int")  # type: ignore[arg-type]
