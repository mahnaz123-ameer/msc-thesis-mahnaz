import pytest
from attr._cmp import cmp_using


def test_creates_comparable_class_with_default_arguments():
    comparable = cmp_using()

    assert isinstance(comparable, type)
    assert comparable.__name__ == "Comparable"


def test_uses_custom_class_name():
    comparable = cmp_using(class_name="CustomComparable")

    assert comparable.__name__ == "CustomComparable"


def test_class_name_can_be_none():
    comparable = cmp_using(class_name=None)

    assert comparable.__name__ == "None"


def test_instances_store_value():
    comparable = cmp_using()
    instance = comparable(42)

    assert instance.value == 42


def test_instances_can_store_different_value_types():
    comparable = cmp_using()

    assert comparable(10).value == 10
    assert comparable("hello").value == "hello"
    assert comparable(None).value is None


def test_instances_have_slots():
    comparable = cmp_using()
    instance = comparable(10)

    assert not hasattr(instance, "__dict__")


def test_instances_do_not_allow_arbitrary_attributes():
    comparable = cmp_using()
    instance = comparable(10)

    with pytest.raises(AttributeError):
        instance.extra = "value"


def test_equality_uses_custom_eq_function():
    comparable = cmp_using(eq=lambda self, other: self.value == other.value)

    assert comparable(10) == comparable(10)
    assert comparable(10) != comparable(20)


def test_equality_can_use_custom_comparison_logic():
    comparable = cmp_using(eq=lambda self, other: self.value.lower() == other.value.lower())

    assert comparable("Hello") == comparable("hello")


def test_inequality_uses_negation_of_equality():
    comparable = cmp_using(eq=lambda self, other: self.value == other.value)

    assert comparable(10) != comparable(20)
    assert not (comparable(10) != comparable(10))


def test_less_than_uses_custom_lt_function():
    comparable = cmp_using(
        eq=lambda self, other: self.value == other.value,
        lt=lambda self, other: self.value < other.value,
    )

    assert comparable(1) < comparable(2)
    assert not (comparable(2) < comparable(1))


def test_less_than_or_equal_uses_custom_le_function():
    comparable = cmp_using(
        eq=lambda self, other: self.value == other.value,
        le=lambda self, other: self.value <= other.value,
    )

    assert comparable(1) <= comparable(2)
    assert comparable(2) <= comparable(2)
    assert not (comparable(3) <= comparable(2))


def test_greater_than_uses_custom_gt_function():
    comparable = cmp_using(
        eq=lambda self, other: self.value == other.value,
        gt=lambda self, other: self.value > other.value,
    )

    assert comparable(2) > comparable(1)
    assert not (comparable(1) > comparable(2))


def test_greater_than_or_equal_uses_custom_ge_function():
    comparable = cmp_using(
        eq=lambda self, other: self.value == other.value,
        ge=lambda self, other: self.value >= other.value,
    )

    assert comparable(2) >= comparable(1)
    assert comparable(2) >= comparable(2)
    assert not (comparable(1) >= comparable(2))


def test_lt_generates_remaining_ordering_methods():
    comparable = cmp_using(
        eq=lambda self, other: self.value == other.value,
        lt=lambda self, other: self.value < other.value,
    )

    first = comparable(1)
    second = comparable(2)

    assert first < second
    assert first <= second
    assert second > first
    assert second >= first


def test_le_generates_remaining_ordering_methods():
    comparable = cmp_using(
        eq=lambda self, other: self.value == other.value,
        le=lambda self, other: self.value <= other.value,
    )

    first = comparable(1)
    second = comparable(2)

    assert first <= second
    assert first < second
    assert second > first
    assert second >= first


def test_gt_generates_remaining_ordering_methods():
    comparable = cmp_using(
        eq=lambda self, other: self.value == other.value,
        gt=lambda self, other: self.value > other.value,
    )

    first = comparable(1)
    second = comparable(2)

    assert second > first
    assert second >= first
    assert first < second
    assert first <= second


def test_ge_generates_remaining_ordering_methods():
    comparable = cmp_using(
        eq=lambda self, other: self.value == other.value,
        ge=lambda self, other: self.value >= other.value,
    )

    first = comparable(1)
    second = comparable(2)

    assert second >= first
    assert second > first
    assert first < second
    assert first <= second


def test_all_four_ordering_functions_can_be_provided():
    comparable = cmp_using(
        eq=lambda self, other: self.value == other.value,
        lt=lambda self, other: self.value < other.value,
        le=lambda self, other: self.value <= other.value,
        gt=lambda self, other: self.value > other.value,
        ge=lambda self, other: self.value >= other.value,
    )

    first = comparable(1)
    second = comparable(2)

    assert first < second
    assert first <= second
    assert second > first
    assert second >= first


def test_ordering_without_eq_raises_value_error():
    with pytest.raises(ValueError, match="eq must be define"):
        cmp_using(lt=lambda self, other: self.value < other.value)


@pytest.mark.parametrize(
    "ordering_function",
    [
        lambda self, other: self.value <= other.value,
        lambda self, other: self.value > other.value,
        lambda self, other: self.value >= other.value,
    ],
)
def test_each_single_ordering_function_without_eq_raises_value_error(
    ordering_function,
):
    with pytest.raises(ValueError, match="eq must be define"):
        cmp_using(lt=ordering_function)


def test_eq_without_ordering_functions_does_not_raise():
    comparable = cmp_using(eq=lambda self, other: self.value == other.value)

    assert comparable(1) == comparable(1)
    assert comparable(1) != comparable(2)


def test_no_comparison_functions_creates_class_without_comparison_methods():
    comparable = cmp_using()

    assert "__eq__" not in comparable.__dict__
    assert "__lt__" not in comparable.__dict__
    assert "__le__" not in comparable.__dict__
    assert "__gt__" not in comparable.__dict__
    assert "__ge__" not in comparable.__dict__


def test_same_type_equality_is_supported_by_default():
    comparable = cmp_using(eq=lambda self, other: self.value == other.value)

    assert comparable(10) == comparable(10)


def test_different_types_return_not_implemented_for_equality():
    comparable = cmp_using(eq=lambda self, other: self.value == other.value)

    class OtherComparable(comparable):
        pass

    first = comparable(10)
    second = OtherComparable(10)

    assert comparable.__eq__(first, second) is NotImplemented


def test_different_types_return_not_implemented_for_ordering():
    comparable = cmp_using(
        eq=lambda self, other: self.value == other.value,
        lt=lambda self, other: self.value < other.value,
    )

    class OtherComparable(comparable):
        pass

    first = comparable(10)
    second = OtherComparable(20)

    assert comparable.__lt__(first, second) is NotImplemented


def test_same_type_requirement_can_be_disabled_for_equality():
    comparable = cmp_using(
        eq=lambda self, other: self.value == other.value,
        require_same_type=False,
    )

    class OtherComparable(comparable):
        pass

    assert comparable(10) == OtherComparable(10)


def test_same_type_requirement_can_be_disabled_for_ordering():
    comparable = cmp_using(
        eq=lambda self, other: self.value == other.value,
        lt=lambda self, other: self.value < other.value,
        require_same_type=False,
    )

    class OtherComparable(comparable):
        pass

    assert comparable(10) < OtherComparable(20)


def test_comparison_between_unrelated_types_returns_not_implemented():
    comparable = cmp_using(
        eq=lambda self, other: self.value == other.value,
        lt=lambda self, other: self.value < other.value,
    )

    instance = comparable(10)

    assert comparable.__eq__(instance, object()) is NotImplemented
    assert comparable.__lt__(instance, object()) is NotImplemented


def test_comparison_function_receives_both_instances():
    received = []

    def compare(self, other):
        received.append((self.value, other.value))
        return self.value == other.value

    comparable = cmp_using(eq=compare)

    comparable(1) == comparable(2)

    assert received == [(1, 2)]


def test_custom_comparison_function_exception_is_propagated():
    def compare(self, other):
        raise RuntimeError("comparison failed")

    comparable = cmp_using(eq=compare)

    with pytest.raises(RuntimeError, match="comparison failed"):
        comparable(1) == comparable(2)


def test_comparison_function_return_value_is_used():
    comparable = cmp_using(eq=lambda self, other: "custom result")

    assert (comparable(1) == comparable(2)) == "custom result"


def test_invalid_eq_argument_raises_type_error_when_comparing():
    comparable = cmp_using(eq=42)

    with pytest.raises(TypeError):
        comparable(1) == comparable(2)


def test_invalid_lt_argument_raises_type_error_when_comparing():
    comparable = cmp_using(
        eq=lambda self, other: self.value == other.value,
        lt=42,
    )

    with pytest.raises(TypeError):
        comparable(1) < comparable(2)


def test_class_can_be_instantiated_multiple_times():
    comparable = cmp_using()

    first = comparable(1)
    second = comparable(2)

    assert first.value == 1
    assert second.value == 2


def test_class_name_is_preserved_for_custom_name():
    comparable = cmp_using(
        eq=lambda self, other: self.value == other.value,
        class_name="NumberComparator",
    )

    assert comparable.__name__ == "NumberComparator"


def test_instances_of_separately_created_classes_are_different_types():
    first_class = cmp_using(eq=lambda self, other: self.value == other.value)
    second_class = cmp_using(eq=lambda self, other: self.value == other.value)

    first = first_class(10)
    second = second_class(10)

    assert first_class is not second_class
    assert first_class.__eq__(first, second) is NotImplemented


def test_comparison_with_same_instance():
    comparable = cmp_using(
        eq=lambda self, other: self.value == other.value,
        lt=lambda self, other: self.value < other.value,
    )
    instance = comparable(10)

    assert instance == instance
    assert not (instance < instance)


def test_comparison_with_none_value():
    comparable = cmp_using(eq=lambda self, other: self.value is other.value)

    assert comparable(None) == comparable(None)


def test_comparison_with_string_values():
    comparable = cmp_using(
        eq=lambda self, other: self.value == other.value,
        lt=lambda self, other: self.value < other.value,
    )

    assert comparable("apple") < comparable("banana")
