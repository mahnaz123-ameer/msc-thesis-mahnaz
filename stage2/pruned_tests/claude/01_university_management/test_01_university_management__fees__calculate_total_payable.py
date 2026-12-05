import pytest
from fees import calculate_total_payable


def test_tuition_only():
    assert calculate_total_payable(50000) == 50000


def test_all_components():
    assert calculate_total_payable(50000, fine=500, hostel=24000, meal=4500, other=1000) == 80000


def test_positional_arguments():
    assert calculate_total_payable(100, 10, 20, 30, 40) == 200


def test_all_zero():
    assert calculate_total_payable(0) == 0


def test_float_values():
    assert calculate_total_payable(100.5, fine=0.25) == pytest.approx(100.75)


def test_negative_tuition_returns_none():
    assert calculate_total_payable(-1) is None


def test_negative_fine_returns_none():
    assert calculate_total_payable(100, fine=-10) is None


def test_negative_hostel_returns_none():
    assert calculate_total_payable(100, hostel=-0.01) is None


def test_negative_meal_returns_none():
    assert calculate_total_payable(100, meal=-5) is None


def test_negative_other_returns_none():
    assert calculate_total_payable(100, other=-1) is None


def test_large_values():
    assert calculate_total_payable(10**9, other=10**9) == 2 * 10**9


def test_missing_tuition_raises_type_error():
    with pytest.raises(TypeError):
        calculate_total_payable()


def test_none_tuition_raises_type_error():
    with pytest.raises(TypeError):
        calculate_total_payable(None)


def test_string_component_raises_type_error():
    with pytest.raises(TypeError):
        calculate_total_payable(100, fine="10")


def test_unknown_keyword_raises_type_error():
    with pytest.raises(TypeError):
        calculate_total_payable(100, transport=50)
