import pytest

from attr.filters import exclude


class FakeAttribute:
    def __init__(self, name):
        self.name = name

    def __eq__(self, other):
        return isinstance(other, FakeAttribute) and other.name == self.name

    def __hash__(self):
        return hash(self.name)


A = FakeAttribute("a")
B = FakeAttribute("b")


def test_exclude_nothing_allows_everything():
    f = exclude()
    assert f(A, 1) is True
    assert f(B, "x") is True


def test_exclude_by_type():
    f = exclude(int)
    assert f(A, 1) is False
    assert f(A, "1") is True


def test_exclude_by_multiple_types():
    f = exclude(int, str)
    assert f(A, 1) is False
    assert f(A, "s") is False
    assert f(A, 1.5) is True


def test_exclude_type_exact_class_only():
    # bool is a subclass of int, but check uses value.__class__ in cls
    f = exclude(int)
    assert f(A, True) is True


def test_exclude_by_name():
    f = exclude("a")
    assert f(A, 1) is False
    assert f(B, 1) is True


def test_exclude_by_multiple_names():
    f = exclude("a", "b")
    assert f(A, 1) is False
    assert f(B, 1) is False
    assert f(FakeAttribute("c"), 1) is True


def test_exclude_by_attribute():
    f = exclude(A)
    assert f(A, 1) is False
    assert f(B, 1) is True


def test_exclude_mixed():
    f = exclude(str, "b")
    assert f(A, "x") is False
    assert f(B, 1) is False
    assert f(A, 1) is True


def test_exclude_none_value_type():
    f = exclude(type(None))
    assert f(A, None) is False
    assert f(A, 0) is True


def test_exclude_returns_callable():
    assert callable(exclude(int))


def test_exclude_name_not_matching_value():
    f = exclude("a")
    # the string "a" as a value is not excluded, only the field name
    assert f(B, "a") is True


def test_exclude_missing_name_attribute_raises():
    f = exclude("a")
    with pytest.raises(AttributeError):
        f(object(), 1)
