import math
import pytest

from fees import calculate_merit_scholarship_percent


def test_zero_scholarship_for_cgpa_below_three():
    assert calculate_merit_scholarship_percent(2.5) == 0
    assert calculate_merit_scholarship_percent(1.2) == 0
    assert calculate_merit_scholarship_percent(2.99) == 0


def test_twenty_five_percent_scholarship_tier():
    assert calculate_merit_scholarship_percent(3.1) == 25
    assert calculate_merit_scholarship_percent(3.24) == 25


def test_fifty_percent_scholarship_tier():
    assert calculate_merit_scholarship_percent(3.35) == 50
    assert calculate_merit_scholarship_percent(3.49) == 50


def test_seventy_five_percent_scholarship_tier():
    assert calculate_merit_scholarship_percent(3.6) == 75
    assert calculate_merit_scholarship_percent(3.74) == 75


def test_full_scholarship_tier():
    assert calculate_merit_scholarship_percent(3.85) == 100
    assert calculate_merit_scholarship_percent(3.95) == 100


def test_exact_boundary_values():
    assert calculate_merit_scholarship_percent(0) == 0
    assert calculate_merit_scholarship_percent(0.0) == 0
    assert calculate_merit_scholarship_percent(3.0) == 25
    assert calculate_merit_scholarship_percent(3.25) == 50
    assert calculate_merit_scholarship_percent(3.5) == 75
    assert calculate_merit_scholarship_percent(3.75) == 100
    assert calculate_merit_scholarship_percent(4.0) == 100


def test_out_of_range_cgpa_returns_none():
    assert calculate_merit_scholarship_percent(-0.01) is None
    assert calculate_merit_scholarship_percent(-4.0) is None
    assert calculate_merit_scholarship_percent(4.01) is None
    assert calculate_merit_scholarship_percent(10.0) is None


def test_non_numeric_cgpa_raises_type_error():
    with pytest.raises(TypeError):
        calculate_merit_scholarship_percent("3.8")  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        calculate_merit_scholarship_percent(None)  # type: ignore[arg-type]


def test_nan_and_infinity_inputs():
    assert calculate_merit_scholarship_percent(math.nan) == 0
    assert calculate_merit_scholarship_percent(math.inf) is None
    assert calculate_merit_scholarship_percent(-math.inf) is None
