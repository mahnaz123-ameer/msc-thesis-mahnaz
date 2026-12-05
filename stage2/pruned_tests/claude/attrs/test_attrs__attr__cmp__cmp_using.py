import math
import operator

import pytest

from attr._cmp import cmp_using


# ---------- Helpers ----------

def abs_eq(a, b):
    return abs(a) == abs(b)


def abs_lt(a, b):
    return abs(a) < abs(b)


def abs_le(a, b):
    return abs(a) <= abs(b)


def abs_gt(a, b):
    return abs(a) > abs(b)


def abs_ge(a, b):
    return abs(a) >= abs(b)


def recording(func, calls):
    def wrapper(a, b):
        calls.append((a, b))
        return func(a, b)
    return wrapper


# ---------- Class creation ----------

def test_returns_a_class():
    C = cmp_using(eq=operator.eq)
    assert isinstance(C, type)


def test_default_class_name():
    assert cmp_using(eq=operator.eq).__name__ == "Comparable"


def test_custom_class_name():
    assert cmp_using(eq=operator.eq, class_name="AbsCompare").__name__ == "AbsCompare"


def test_each_call_returns_new_class():
    A = cmp_using(eq=operator.eq)
    B = cmp_using(eq=operator.eq)
    assert A is not B


def test_instance_stores_value():
    C = cmp_using(eq=operator.eq)
    assert C(42).value == 42


def test_init_requires_value():
    C = cmp_using(eq=operator.eq)
    with pytest.raises(TypeError):
        C()


def test_init_rejects_extra_arguments():
    C = cmp_using(eq=operator.eq)
    with pytest.raises(TypeError):
        C(1, 2)


def test_value_keyword_argument():
    C = cmp_using(eq=operator.eq)
    assert C(value="x").value == "x"


def test_class_uses_slots():
    C = cmp_using(eq=operator.eq)
    assert "value" in C.__slots__
    obj = C(1)
    assert not hasattr(obj, "__dict__")
    with pytest.raises(AttributeError):
        obj.other = 2


def test_value_can_be_reassigned():
    C = cmp_using(eq=operator.eq)
    obj = C(1)
    obj.value = 5
    assert obj.value == 5
    assert obj == C(5)


def test_requirements_lists_are_not_shared_between_classes():
    A = cmp_using(eq=operator.eq, require_same_type=True)
    B = cmp_using(eq=operator.eq, require_same_type=False)
    assert len(A._requirements) == 1
    assert B._requirements == []


# ---------- No functions provided ----------

def test_no_functions_creates_class_without_custom_methods():
    C = cmp_using()
    assert "__eq__" not in C.__dict__
    assert "__lt__" not in C.__dict__


def test_no_functions_falls_back_to_identity_equality():
    C = cmp_using()
    a = C(1)
    assert a == a
    assert C(1) != C(1)


def test_no_functions_ordering_raises_type_error():
    C = cmp_using()
    with pytest.raises(TypeError):
        C(1) < C(2)


# ---------- Equality ----------

def test_eq_uses_custom_function():
    C = cmp_using(eq=abs_eq)
    assert C(-3) == C(3)
    assert not (C(-3) == C(4))


def test_ne_is_inverse_of_eq():
    C = cmp_using(eq=abs_eq)
    assert C(-3) != C(4)
    assert not (C(-3) != C(3))


def test_eq_and_ne_defined_when_eq_given():
    C = cmp_using(eq=operator.eq)
    assert "__eq__" in C.__dict__
    assert "__ne__" in C.__dict__


def test_eq_receives_wrapped_values():
    calls = []
    C = cmp_using(eq=recording(operator.eq, calls))
    C("a") == C("b")
    assert calls == [("a", "b")]


def test_eq_result_is_returned_unchanged():
    C = cmp_using(eq=lambda a, b: "truthy")
    assert C(1).__eq__(C(2)) == "truthy"


def test_eq_function_returning_not_implemented():
    C = cmp_using(eq=lambda a, b: NotImplemented)
    assert C(1).__eq__(C(1)) is NotImplemented
    assert C(1).__ne__(C(1)) is NotImplemented
    # Python falls back to identity when both sides return NotImplemented
    x = C(1)
    assert x == x
    assert not (C(1) == C(1))


def test_eq_for_numpy_like_arrays_via_custom_function():
    C = cmp_using(eq=lambda a, b: list(a) == list(b))
    assert C((1, 2)) == C((1, 2))
    assert C((1, 2)) != C((2, 1))


def test_eq_only_class_has_no_ordering():
    C = cmp_using(eq=operator.eq)
    with pytest.raises(TypeError):
        C(1) < C(2)


def test_eq_method_metadata():
    C = cmp_using(eq=operator.eq)
    assert C.__eq__.__name__ == "__eq__"
    assert "==" in C.__eq__.__doc__


def test_nan_handled_by_custom_eq():
    C = cmp_using(eq=lambda a, b: (math.isnan(a) and math.isnan(b)) or a == b)
    assert C(float("nan")) == C(float("nan"))


def test_eq_function_exception_propagates():
    def boom(a, b):
        raise RuntimeError("boom")

    C = cmp_using(eq=boom)
    with pytest.raises(RuntimeError):
        C(1) == C(1)


# ---------- Ordering with total_ordering ----------

def test_lt_with_eq_produces_full_ordering():
    C = cmp_using(eq=abs_eq, lt=abs_lt)
    assert C(1) < C(-2)
    assert C(-2) > C(1)
    assert C(-2) >= C(2)
    assert C(2) <= C(-2)
    assert C(1) <= C(-2)


def test_le_with_eq_produces_full_ordering():
    C = cmp_using(eq=abs_eq, le=abs_le)
    assert C(1) <= C(-1)
    assert C(1) < C(-2)
    assert C(-3) > C(2)
    assert C(-3) >= C(3)


def test_gt_with_eq_produces_full_ordering():
    C = cmp_using(eq=abs_eq, gt=abs_gt)
    assert C(-5) > C(4)
    assert C(4) < C(-5)
    assert C(4) <= C(-4)
    assert C(4) >= C(-4)


def test_ge_with_eq_produces_full_ordering():
    C = cmp_using(eq=abs_eq, ge=abs_ge)
    assert C(-5) >= C(5)
    assert C(-5) > C(4)
    assert C(4) < C(-5)
    assert C(4) <= C(-4)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"lt": abs_lt},
        {"le": abs_le},
        {"gt": abs_gt},
        {"ge": abs_ge},
        {"lt": abs_lt, "gt": abs_gt},
        {"lt": abs_lt, "le": abs_le, "gt": abs_gt},
    ],
)
def test_partial_ordering_completed_by_total_ordering(kwargs):
    C = cmp_using(eq=abs_eq, **kwargs)
    for name in ("__lt__", "__le__", "__gt__", "__ge__"):
        assert hasattr(C, name)
    assert C(1) < C(-2)
    assert C(-2) > C(1)
    assert C(-2) <= C(2)
    assert C(-2) >= C(2)


def test_sorting_uses_custom_order():
    C = cmp_using(eq=abs_eq, lt=abs_lt)
    items = [C(-3), C(1), C(-2), C(0)]
    assert [c.value for c in sorted(items)] == [0, 1, -2, -3]


def test_min_and_max_use_custom_order():
    C = cmp_using(eq=abs_eq, lt=abs_lt)
    items = [C(-3), C(1), C(2)]
    assert min(items).value == 1
    assert max(items).value == -3


def test_custom_order_can_reverse_natural_order():
    C = cmp_using(eq=operator.eq, lt=operator.gt)
    assert C(5) < C(1)
    assert [c.value for c in sorted([C(1), C(3), C(2)])] == [3, 2, 1]


def test_order_function_receives_values():
    calls = []
    C = cmp_using(eq=operator.eq, lt=recording(operator.lt, calls))
    C(1) < C(2)
    assert calls == [(1, 2)]


def test_order_method_metadata():
    C = cmp_using(eq=operator.eq, lt=operator.lt, le=operator.le,
                  gt=operator.gt, ge=operator.ge)
    for name, symbol in (("lt", "<"), ("le", "<="), ("gt", ">"), ("ge", ">=")):
        method = getattr(C, f"__{name}__")
        assert method.__name__ == f"__{name}__"
        assert symbol in method.__doc__


# ---------- All four order functions ----------

def test_all_four_order_functions_with_eq():
    C = cmp_using(eq=operator.eq, lt=operator.lt, le=operator.le,
                  gt=operator.gt, ge=operator.ge)
    assert C(1) < C(2)
    assert C(2) <= C(2)
    assert C(3) > C(2)
    assert C(3) >= C(3)
    assert C(3) == C(3)
    assert C(3) != C(4)


def test_all_four_order_functions_without_eq_is_allowed():
    C = cmp_using(lt=operator.lt, le=operator.le, gt=operator.gt, ge=operator.ge)
    assert C(1) < C(2)
    assert C(2) <= C(2)
    assert C(3) > C(2)
    assert C(3) >= C(3)
    # equality falls back to identity
    assert C(3) != C(3)


def test_all_four_functions_are_used_directly():
    calls = []

    def make(name, op):
        def f(a, b):
            calls.append(name)
            return op(a, b)
        return f

    C = cmp_using(eq=operator.eq, lt=make("lt", operator.lt), le=make("le", operator.le),
                  gt=make("gt", operator.gt), ge=make("ge", operator.ge))
    C(1) < C(2)
    C(1) <= C(2)
    C(1) > C(2)
    C(1) >= C(2)
    assert calls == ["lt", "le", "gt", "ge"]


# ---------- Missing eq with partial ordering ----------

@pytest.mark.parametrize(
    "kwargs",
    [
        {"lt": operator.lt},
        {"le": operator.le},
        {"gt": operator.gt},
        {"ge": operator.ge},
        {"lt": operator.lt, "gt": operator.gt},
        {"lt": operator.lt, "le": operator.le, "gt": operator.gt},
    ],
)
def test_partial_ordering_without_eq_raises_value_error(kwargs):
    with pytest.raises(ValueError, match="eq must be define"):
        cmp_using(**kwargs)


def test_partial_ordering_without_eq_with_same_type_false_raises():
    with pytest.raises(ValueError):
        cmp_using(lt=operator.lt, require_same_type=False)


# ---------- require_same_type ----------

def test_same_type_required_by_default():
    C = cmp_using(eq=operator.eq)
    assert C(1).__eq__(C(1.0)) is NotImplemented


def test_different_value_types_are_not_equal_by_default():
    C = cmp_using(eq=operator.eq)
    assert not (C(1) == C(1.0))
    assert C(1) != C(1.0)


def test_same_type_values_compare_normally():
    C = cmp_using(eq=operator.eq)
    assert C(1) == C(1)


def test_same_type_check_is_exact_not_subclass():
    class MyInt(int):
        pass

    C = cmp_using(eq=operator.eq)
    assert C(1).__eq__(C(MyInt(1))) is NotImplemented


def test_same_type_function_not_called_for_mismatch():
    calls = []
    C = cmp_using(eq=recording(operator.eq, calls))
    C(1) == C("1")
    assert calls == []


def test_ordering_different_types_raises_type_error_by_default():
    C = cmp_using(eq=operator.eq, lt=operator.lt)
    assert C(1).__lt__(C(2.0)) is NotImplemented
    with pytest.raises(TypeError):
        C(1) < C(2.0)


def test_require_same_type_false_allows_mixed_types():
    C = cmp_using(eq=operator.eq, lt=operator.lt, require_same_type=False)
    assert C(1) == C(1.0)
    assert C(1) < C(2.5)


def test_require_same_type_false_has_no_requirements():
    C = cmp_using(eq=operator.eq, require_same_type=False)
    assert C._requirements == []


def test_require_same_type_true_has_one_requirement():
    C = cmp_using(eq=operator.eq)
    assert len(C._requirements) == 1


def test_require_same_type_truthy_value():
    C = cmp_using(eq=operator.eq, require_same_type=1)
    assert C(1).__eq__(C(1.0)) is NotImplemented


def test_require_same_type_falsy_value():
    C = cmp_using(eq=operator.eq, require_same_type=0)
    assert C(1) == C(1.0)


def test_comparison_across_two_generated_classes():
    A = cmp_using(eq=operator.eq)
    B = cmp_using(eq=operator.eq)
    # same-type check is on wrapped values, not on wrapper classes
    assert A(1) == B(1)


# ---------- Integration with attrs ----------

def test_integration_with_attrs_field_eq():
    import attr

    @attr.s
    class Point:
        x = attr.ib(eq=cmp_using(eq=abs_eq))

    assert Point(-1) == Point(1)
    assert Point(-1) != Point(2)


def test_integration_with_attrs_field_order():
    import attr

    @attr.s(order=True)
    class Item:
        x = attr.ib(eq=cmp_using(eq=abs_eq, lt=abs_lt))

    assert Item(1) < Item(-2)
    assert sorted([Item(-3), Item(1)])[0].x == 1


# ---------- Invalid inputs ----------

def test_comparing_with_non_wrapped_object_raises_attribute_error():
    C = cmp_using(eq=operator.eq)
    with pytest.raises(AttributeError):
        C(1) == 1


def test_comparing_with_non_wrapped_object_without_same_type():
    C = cmp_using(eq=operator.eq, require_same_type=False)
    with pytest.raises(AttributeError):
        C(1) == 1


def test_non_callable_eq_raises_on_use():
    C = cmp_using(eq="not callable")
    with pytest.raises(TypeError):
        C(1) == C(1)


def test_non_callable_lt_raises_on_use():
    C = cmp_using(eq=operator.eq, lt=123)
    with pytest.raises(TypeError):
        C(1) < C(2)


def test_eq_with_wrong_arity_raises_on_use():
    C = cmp_using(eq=lambda a: True)
    with pytest.raises(TypeError):
        C(1) == C(1)


def test_invalid_class_name_type_raises_type_error():
    with pytest.raises(TypeError):
        cmp_using(eq=operator.eq, class_name=123)


def test_none_class_name_raises_type_error():
    with pytest.raises(TypeError):
        cmp_using(eq=operator.eq, class_name=None)


def test_unknown_keyword_argument_raises_type_error():
    with pytest.raises(TypeError):
        cmp_using(ne=operator.ne)


def test_too_many_positional_arguments_raises_type_error():
    with pytest.raises(TypeError):
        cmp_using(operator.eq, operator.lt, operator.le, operator.gt,
                  operator.ge, True, "C", "extra")


def test_positional_arguments_follow_signature_order():
    C = cmp_using(abs_eq, abs_lt, None, None, None, False, "Pos")
    assert C.__name__ == "Pos"
    assert C(-1) == C(1)
    assert C(1)
