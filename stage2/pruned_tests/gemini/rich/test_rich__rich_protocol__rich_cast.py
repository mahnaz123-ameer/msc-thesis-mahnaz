import pytest
from rich.protocol import rich_cast


class Once:
    def __rich__(self):
        return "casted"


class ChainA:
    def __rich__(self):
        return Once()


class CycleA:
    def __rich__(self):
        return CycleB()


class CycleB:
    def __rich__(self):
        return CycleA()


class Gibberish:
    def __getattr__(self, name):
        return lambda: self

    def __repr__(self):
        return "<Gibberish>"


def test_rich_cast_plain_values():
    assert rich_cast("hello") == "hello"
    assert rich_cast(123) == 123
    assert rich_cast(None) is None


def test_rich_cast_single_and_chained():
    assert rich_cast(Once()) == "casted"
    assert rich_cast(ChainA()) == "casted"


def test_rich_cast_does_not_cast_classes():
    assert rich_cast(Once) is Once


def test_rich_cast_prevents_infinite_cycle():
    res = rich_cast(CycleA())
    assert isinstance(res, CycleB)


def test_rich_cast_gibberish_object():
    g = Gibberish()
    assert rich_cast(g) == "<Gibberish>"
