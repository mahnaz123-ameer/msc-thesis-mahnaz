import pytest
from billing import calculate_medicine_bill


def test_single_medicine():
    assert calculate_medicine_bill([(100, 2)]) == 200


def test_multiple_medicines():
    assert calculate_medicine_bill([(100, 2), (50, 3), (10, 1)]) == 360


def test_float_prices_rounded():
    assert calculate_medicine_bill([(10.5, 2), (3.333, 3)]) == 31.0


def test_rounding_to_two_places():
    assert calculate_medicine_bill([(0.333, 1)]) == 0.33


def test_empty_list_returns_zero_float():
    result = calculate_medicine_bill([])
    assert result == 0.0
    assert isinstance(result, float)


def test_none_returns_zero():
    assert calculate_medicine_bill(None) == 0.0


def test_zero_quantity():
    assert calculate_medicine_bill([(100, 0)]) == 0


def test_zero_price():
    assert calculate_medicine_bill([(0, 10)]) == 0


def test_list_of_lists_supported():
    assert calculate_medicine_bill([[20, 2], [5, 4]]) == 60


def test_malformed_tuple_raises_value_error():
    with pytest.raises(ValueError):
        calculate_medicine_bill([(100,)])


def test_too_many_values_raises_value_error():
    with pytest.raises(ValueError):
        calculate_medicine_bill([(100, 2, 3)])


def test_non_numeric_price_raises_type_error():
    with pytest.raises(TypeError):
        calculate_medicine_bill([(None, 2)])
