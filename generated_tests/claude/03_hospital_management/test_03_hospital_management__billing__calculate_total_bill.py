import pytest
from billing import calculate_total_bill


def test_basic_total_without_optional():
    assert calculate_total_bill(500, 2000, 300, 800) == 3600


def test_total_with_surgery_and_other():
    assert calculate_total_bill(500, 2000, 300, 800, surgery=10000, other=200) == 13800


def test_positional_optional_args():
    assert calculate_total_bill(1, 2, 3, 4, 5, 6) == 21


def test_all_zero():
    assert calculate_total_bill(0, 0, 0, 0) == 0


def test_float_values_rounded():
    assert calculate_total_bill(0.1, 0.2, 0.3, 0.4) == 1.0


def test_rounding_two_places():
    assert calculate_total_bill(10.555, 0, 0, 0) == round(10.555, 2)


def test_negative_consultation_returns_none():
    assert calculate_total_bill(-1, 0, 0, 0) is None


def test_negative_bed_charge_returns_none():
    assert calculate_total_bill(0, -1, 0, 0) is None


def test_negative_medicine_returns_none():
    assert calculate_total_bill(0, 0, -1, 0) is None


def test_negative_lab_tests_returns_none():
    assert calculate_total_bill(0, 0, 0, -1) is None


def test_negative_surgery_returns_none():
    assert calculate_total_bill(100, 100, 100, 100, surgery=-5) is None


def test_negative_other_returns_none():
    assert calculate_total_bill(100, 100, 100, 100, other=-0.01) is None


def test_none_value_raises_type_error():
    with pytest.raises(TypeError):
        calculate_total_bill(None, 0, 0, 0)


def test_missing_required_argument_raises_type_error():
    with pytest.raises(TypeError):
        calculate_total_bill(100, 200, 300)
