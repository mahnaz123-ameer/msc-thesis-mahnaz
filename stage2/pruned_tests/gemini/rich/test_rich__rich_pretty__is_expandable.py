from dataclasses import dataclass
import pytest
from rich.pretty import is_expandable


@dataclass
class DC:
    a: int


class WithRichRepr:
    def __rich_repr__(self):
        yield "x", 1


class Plain:
    pass


def test_is_expandable_containers():
    assert is_expandable([1, 2]) is True
    assert is_expandable((1, 2)) is True
    assert is_expandable({"a": 1}) is True
    assert is_expandable({1, 2}) is True
    assert is_expandable(frozenset([1])) is True


def test_is_expandable_dataclass_and_rich_repr():
    assert is_expandable(DC(1)) is True
    assert is_expandable(WithRichRepr()) is True


def test_is_expandable_classes_return_false():
    assert is_expandable(DC) is False
    assert is_expandable(list) is False
    assert is_expandable(WithRichRepr) is False


def test_is_expandable_primitives_and_plain():
    assert is_expandable(42) is False
    assert is_expandable("hello") is False
    assert is_expandable(None) is False
    assert is_expandable(Plain()) is False
