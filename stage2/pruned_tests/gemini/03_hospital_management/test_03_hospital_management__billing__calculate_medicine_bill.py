import pytest
from billing import calculate_medicine_bill


def test_normal_case():
    # Regular list of medicines with price and quantity
    medicines = [(10.50, 2), (5.00, 3)]
    # (10.50 * 2) + (5.00 * 3) = 21.00 + 15.00 = 36.00
    assert calculate_medicine_bill(medicines) == 36.0


def test_single_item():
    # Single medicine item
    medicines = [(15.75, 4)]
    # 15.75 * 4 = 63.00
    assert calculate_medicine_bill(medicines) == 63.0


def test_empty_list():
    # Empty list should return 0.0
    assert calculate_medicine_bill([]) == 0.0


def test_rounding_precision():
    # Test that results are rounded to 2 decimal places
    medicines = [(1.111, 3), (2.222, 3)]
    # (3.333) + (6.666) = 9.999 -> rounds to 10.0
    assert calculate_medicine_bill(medicines) == 10.0


def test_zero_quantity_or_price():
    # Items with zero price or quantity
    medicines = [(0.0, 5), (10.0, 0), (0.0, 0)]
    assert calculate_medicine_bill(medicines) == 0.0


def test_floating_point_quantities():
    # Quantities as floats (e.g., partial units/weights)
    medicines = [(10.0, 1.5), (20.0, 0.5)]
    # (10.0 * 1.5) + (20.0 * 0.5) = 15.0 + 10.0 = 25.0
    assert calculate_medicine_bill(medicines) == 25.0


def test_invalid_input_type():
    # Passing something that is not iterable or missing elements should raise TypeError
    with pytest.raises(TypeError):
        calculate_medicine_bill(None)

    with pytest.raises(TypeError):
        calculate_medicine_bill([10])  # Missing quantity element in tuple
