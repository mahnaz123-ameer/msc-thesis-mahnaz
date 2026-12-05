import pytest

from attr._cmp import cmp_using


def test_custom_eq_and_ne_behavior():
    cls = cmp_using(eq=lambda a, b: a.lower() == b.lower())
    x = cls("Hello")
    y = cls("hello")
    z = cls("world")

    assert x == y
    assert not (x != y)
    assert x != z
    assert not (x == z)


def test_full_ordering_with_eq_and_single_comparator():
    cls = cmp_using(eq=lambda a, b: a == b, lt=lambda a, b: a < b)
    a = cls(1)
    b = cls(2)
    c = cls(1)

    assert a < b
    assert a <= b
    assert a <= c
    assert b > a
    assert b >= a
    assert c >= a
    assert a == c
    assert a != b


def test_all_four_ordering_methods_provided_skips_total_ordering():
    cls = cmp_using(
        eq=lambda a, b: a == b,
        lt=lambda a, b: a < b,
        le=lambda a, b: a <= b,
        gt=lambda a, b: a > b,
        ge=lambda a, b: a >= b,
    )

    assert cls(1) < cls(2)
    assert cls(2) <= cls(2)
    assert cls(3) > cls(2)
    assert cls(2) >= cls(2)
    assert cls(2) == cls(2)


def test_require_same_type_true_returns_not_implemented_for_different_types():
    cls = cmp_using(eq=lambda a, b: a == b, lt=lambda a, b: a < b, require_same_type=True)
    obj = cls(10)

    assert obj.__eq__("10") is NotImplemented
    assert obj.__ne__("10") is NotImplemented
    assert obj.__lt__("10") is NotImplemented
    assert obj.__le__("10") is NotImplemented
    assert obj.__gt__("10") is NotImplemented
    assert obj.__ge__("10") is NotImplemented


def test_require_same_type_false_allows_cross_type_comparison():
    cls = cmp_using(eq=lambda a, b: a == b, lt=lambda a, b: a < b, require_same_type=False)
    obj = cls(10)

    assert obj == 10
    assert not (obj != 10)
    assert obj < 20
    assert obj <= 10
    assert obj > 5
    assert obj >= 10


def test_custom_class_name_and_default_class_name():
    default_cls = cmp_using()
    custom_cls = cmp_using(class_name="CustomCmp")

    assert default_cls.__name__ == "Comparable"
    assert custom_cls.__name__ == "CustomCmp"
    assert default_cls("v").value == "v"


def test_ordering_without_eq_raises_value_error():
    with pytest.raises(ValueError, match="eq must be define"):
        cmp_using(lt=lambda a, b: a < b)

    with pytest.raises(ValueError):
        cmp_using(gt=lambda a, b: a > b)


def test_invalid_class_name_or_non_callable_comparator():
    with pytest.raises(TypeError):
        cmp_using(class_name=123)  # type: ignore[arg-type]

    cls = cmp_using(eq="not_callable")  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        _ = cls(1) == cls(1)
