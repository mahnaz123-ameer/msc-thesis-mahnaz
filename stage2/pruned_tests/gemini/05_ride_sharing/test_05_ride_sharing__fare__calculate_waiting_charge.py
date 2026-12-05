import pytest
from fare import calculate_waiting_charge


def test_wait_time_less_than_free_period():
    # wait_mins is less than free_wait_mins (e.g., 2 mins, default free is 3)
    assert calculate_waiting_charge(2) == 0


def test_wait_time_equal_to_free_period():
    # wait_mins equals free_wait_mins
    assert calculate_waiting_charge(3) == 0


def test_wait_time_zero():
    # wait_mins is 0
    assert calculate_waiting_charge(0) == 0


def test_normal_waiting_charge_default_params():
    # wait_mins = 5, free = 3, rate = 5 -> billable = 2 -> charge = 10
    assert calculate_waiting_charge(5) == 10


def test_custom_free_wait_mins():
    # wait_mins = 10, free = 5, rate = 2 -> billable = 5 -> charge = 10
    assert calculate_waiting_charge(10, free_wait_mins=5, rate_per_min=2) == 10


def test_custom_rate_per_min():
    # wait_mins = 6, free = 3, rate = 2.5 -> billable = 3 -> charge = 7.5
    assert calculate_waiting_charge(6, free_wait_mins=3, rate_per_min=2.5) == 7.5


def test_floating_point_rounding():
    # Ensure proper rounding to 2 decimal places
    # wait_mins = 6, free = 3, rate = 0.333 -> billable = 3 -> 3 * 0.333 = 0.999 -> 1.0
    assert calculate_waiting_charge(6, free_wait_mins=3, rate_per_min=0.333) == 1.0


def test_negative_wait_mins():
    # Edge case: negative waiting time should return 0 (since it's <= free_wait_mins)
    assert calculate_waiting_charge(-5) == 0


def test_invalid_wait_mins_type():
    # Invalid input: passing a non-numeric type should raise a TypeError
    with pytest.raises(TypeError):
        calculate_waiting_charge("five")  # type: ignore


def test_invalid_rate_type():
    # Invalid input: passing a non-numeric rate should raise a TypeError
    with pytest.raises(TypeError):
        calculate_waiting_charge(5, rate_per_min="five")  # type: ignore
