import pytest

from attr.filters import include


class FakeAttribute:
    def __init__(self, name):
        self.name = name

    def __eq__(self, other):
        return isinstance(other, FakeAttribute) and other.name == self.name

    def __hash__(self):
        return hash(self.name)


A = FakeAttribute("a")
B = FakeAttribute("b")


def test_include_nothing_allows_nothing():
    f = include()
    assert f(A, 1) is False
    assert f(B, "x") is False


def test_include_by_type():
    f = include(int)
    assert f(A, 1) is True
    assert f(A, "1") is False


def test_include_by_multiple_types():
    f = include(int, str)
    assert f(A, 1) is True
    assert f(A, "s") is True
    assert f(A, 1.5) is False


def test_include_type_exact_class_only():
    f = include(int)
    assert f(A, True) is False


def test_include_by_name():
    f = include("a")
    assert f(A, 1) is True
    assert f(B, 1) is False


def test_include_by_multiple_names():
    f = include("a", "b")
    assert f(A, 1) is True
    assert f(B, 1) is True
    assert f(FakeAttribute("c"), 1) is False


def test_include_by_attribute():
    f = include(A)
    assert f(A, 1) is True
    assert f(B, 1) is False


def test_include_mixed():
    f = include(str, "b")
    assert f(A, "x") is True
    assert f(B, 1) is True
    assert f(A, 1) is False


def test_include_none_type():
    f = include(type(None))
    assert f(A, None) is True
    assert f(A, 0) is False


def test_include_returns_callable():
    assert callable(include("a"))


def test_include_name_not_matching_value():
    f = include("a")
    assert f(B, "a") is False


def test_include_missing_name_attribute_raises():
    f = include("a")
    with pytest.raises(AttributeError):
        f(object(), "not-a-type-in-cls")
