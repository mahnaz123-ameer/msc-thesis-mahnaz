import pytest
from fare import calculate_cancellation_fee


def test_default_policy_is_standard():
    assert calculate_cancellation_fee(100) == 20


@pytest.mark.parametrize(
    "policy, expected",
    [("none", 0), ("standard", 20), ("after_accept", 30), ("after_start", 50)],
)
def test_known_policies(policy, expected):
    assert calculate_cancellation_fee(200, policy) == expected


def test_fee_independent_of_fare_amount():
    assert calculate_cancellation_fee(1, "after_start") == 50
    assert calculate_cancellation_fee(10000, "after_start") == 50


def test_fee_can_exceed_small_fare():
    assert calculate_cancellation_fee(5, "after_start") == 50


def test_small_positive_fare():
    assert calculate_cancellation_fee(0.01) == 20


def test_zero_fare_returns_zero():
    assert calculate_cancellation_fee(0) == 0
    assert calculate_cancellation_fee(0, "after_start") == 0


def test_negative_fare_returns_zero():
    assert calculate_cancellation_fee(-50, "after_accept") == 0


def test_unknown_policy_returns_zero():
    assert calculate_cancellation_fee(100, "unknown") == 0


def test_policy_is_case_sensitive():
    assert calculate_cancellation_fee(100, "STANDARD") == 0


def test_none_policy_value_returns_zero():
    assert calculate_cancellation_fee(100, None) == 0


def test_none_fare_raises_type_error():
    with pytest.raises(TypeError):
        calculate_cancellation_fee(None)


def test_string_fare_raises_type_error():
    with pytest.raises(TypeError):
        calculate_cancellation_fee("100")


def test_unhashable_policy_raises_type_error():
    with pytest.raises(TypeError):
        calculate_cancellation_fee(100, ["standard"])
