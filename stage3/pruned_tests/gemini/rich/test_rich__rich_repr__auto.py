import pytest

from rich.repr import auto


def test_auto_decorates_class_and_generates_repr():
    @auto
    class Point:
        def __init__(self, x: int, y: int) -> None:
            self.x = x
            self.y = y

        def __rich_repr__(self):
            yield "x", self.x
            yield "y", self.y

    p = Point(3, 4)
    assert isinstance(p, Point)
    assert "Point" in repr(p)
    assert "x=3" in repr(p)
    assert "y=4" in repr(p)


def test_auto_parameterized_decorator_with_angular_flag():
    @auto(angular=True)
    class Tag:
        def __init__(self, name: str) -> None:
            self.name = name

        def __rich_repr__(self):
            yield self.name

    t = Tag("div")
    assert repr(t) == "<Tag 'div'>"


def test_auto_class_without_rich_repr_still_works():
    @auto
    class Plain:
        def __init__(self, value: int) -> None:
            self.value = value

    obj = Plain(10)
    assert isinstance(obj, Plain)
    assert isinstance(repr(obj), str)


def test_auto_with_none_or_empty_rich_repr_edge_cases():
    decorator = auto(None)
    assert callable(decorator)

    @auto
    class Empty:
        def __rich_repr__(self):
            return
            yield

    assert isinstance(repr(Empty()), str)


def test_auto_invalid_inputs_raise_expected_exceptions():
    with pytest.raises(TypeError):
        auto("not-a-class")  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        auto(123)  # type: ignore[arg-type]
