from billing import calculate_total_bill
import pytest


def test_calculate_total_bill_normal():
    # Test a typical bill with all parameters provided
    result = calculate_total_bill(
        consultation=150.0,
        bed_charge=500.0,
        medicine=200.5,
        lab_tests=100.25,
        surgery=1500.0,
        other=50.0,
    )
    assert result == 2500.75


def test_calculate_total_bill_default_optional_args():
    # Test with only required parameters (surgery and other default to 0)
    result = calculate_total_bill(
        consultation=100.0,
        bed_charge=200.0,
        medicine=50.0,
        lab_tests=75.0,
    )
    assert result == 425.0


def test_calculate_total_bill_all_zeros():
    # Test when all charges are zero
    result = calculate_total_bill(0, 0, 0, 0, 0, 0)
    assert result == 0.0


def test_calculate_total_bill_floating_point_precision():
    # Test rounding behavior to 2 decimal places
    result = calculate_total_bill(
        consultation=10.111,
        bed_charge=20.222,
        medicine=30.333,
        lab_tests=40.444,
    )
    # Sum is 101.110 -> rounded to 101.11
    assert result == 101.11


@pytest.mark.parametrize(
    "consultation, bed_charge, medicine, lab_tests, surgery, other",
    [
        (-1, 100, 100, 100, 100, 100),
        (100, -1, 100, 100, 100, 100),
        (100, 100, -1, 100, 100, 100),
        (100, 100, 100, -1, 100, 100),
        (100, 100, 100, 100, -1, 100),
        (100, 100, 100, 100, 100, -0.01),
    ],
)
def test_calculate_total_bill_negative_inputs(
    consultation, bed_charge, medicine, lab_tests, surgery, other
):
    # Test that any negative input returns None
    result = calculate_total_bill(
        consultation, bed_charge, medicine, lab_tests, surgery, other
    )
    assert result is None
