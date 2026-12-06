import dataclasses
from collections import defaultdict, deque, OrderedDict

import pytest
from rich.pretty import is_expandable


@dataclasses.dataclass
class DC:
    x: int = 1


class WithRichRepr:
    def __rich_repr__(self):
        yield "a", 1


class Plain:
    pass


@pytest.mark.parametrize(
    "obj",
    [[], [1, 2], (), (1,), {}, {"a": 1}, set(), {1}, frozenset([1]), deque([1]),
     defaultdict(list), OrderedDict()],
)
def test_containers_are_expandable(obj):
    assert is_expandable(obj) is True


@pytest.mark.parametrize("obj", [1, 1.5, "string", b"bytes", None, True, 3j])
def test_scalars_not_expandable(obj):
    assert is_expandable(obj) is False


def test_dataclass_instance_expandable():
    assert is_expandable(DC()) is True


def test_dataclass_class_not_expandable():
    assert is_expandable(DC) is False


def test_rich_repr_instance_expandable():
    assert is_expandable(WithRichRepr()) is True


def test_rich_repr_class_not_expandable():
    assert is_expandable(WithRichRepr) is False


def test_plain_object_not_expandable():
    assert is_expandable(Plain()) is False


def test_container_types_not_expandable():
    assert is_expandable(list) is False
    assert is_expandable(dict) is False


def test_function_not_expandable():
    assert is_expandable(lambda: None) is False
