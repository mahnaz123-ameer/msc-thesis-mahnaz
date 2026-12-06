import pytest

from attr._make import attrib, attrs
from attr.exceptions import FrozenAttributeError


def test_attrs_basic_usage_with_and_without_parentheses():
    @attrs
    class Plain:
        x = attrib()
        y = attrib(default=1)

    @attrs()
    class Called:
        x = attrib()
        y = attrib(default=2)

    p = Plain(10)
    assert (p.x, p.y) == (10, 1)
    assert p == Plain(10, 1)
    assert "Plain(x=10, y=1)" in repr(p)

    c = Called(20)
    assert (c.x, c.y) == (20, 2)


def test_attrs_ordering_str_and_kw_only():
    @attrs(order=True, str=True, kw_only=True)
    class Item:
        priority = attrib()
        label = attrib(default="default")

    a = Item(priority=1)
    b = Item(priority=2, label="high")

    assert a < b
    assert b > a
    assert str(a) == "Item(priority=1, label='default')"

    with pytest.raises(TypeError):
        Item(1)  # type: ignore[misc]


def test_attrs_frozen_and_unsafe_hash_precedence():
    @attrs(frozen=True, unsafe_hash=True)
    class Token:
        value = attrib()

    t1 = Token("abc")
    t2 = Token("abc")

    assert t1 == t2
    assert hash(t1) == hash(t2)

    with pytest.raises(FrozenAttributeError):
        t1.value = "xyz"  # type: ignore[misc]


def test_attrs_empty_class_edge_case():
    @attrs
    class Empty:
        pass

    e1 = Empty()
    e2 = Empty()
    assert e1 == e2
    assert repr(e1) == "Empty()"


def test_attrs_repr_ns_warns_deprecation():
    with pytest.warns(DeprecationWarning, match="repr_ns"):

        @attrs(repr_ns="NS")
        class Widget:
            x = attrib(default=0)

    assert repr(Widget()) == "NS.Widget(x=0)"


def test_attrs_invalid_hash_type_raises_type_error():
    with pytest.raises(TypeError, match="Invalid value for hash"):

        @attrs(hash="yes")  # type: ignore[arg-type]
        class InvalidHash:
            x = attrib()


def test_attrs_invalid_cache_hash_raises_type_error():
    with pytest.raises(TypeError, match="cache_hash"):

        @attrs(cache_hash=True, eq=False)
        class BadCacheHash:
            x = attrib()


def test_attrs_conflicting_cmp_and_eq_raises_value_error():
    with pytest.raises(ValueError):

        @attrs(cmp=True, eq=True)
        class ConflictingCmp:
            x = attrib()
