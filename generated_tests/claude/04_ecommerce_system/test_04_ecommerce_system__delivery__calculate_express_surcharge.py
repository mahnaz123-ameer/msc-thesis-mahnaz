import pytest
from delivery import calculate_express_surcharge


def test_surcharge_default_percent():
    assert calculate_express_surcharge(100) == 50.0


def test_surcharge_default_percent_odd_amount():
    assert calculate_express_surcharge(75) == 37.5


def test_surcharge_custom_percent():
    assert calculate_express_surcharge(60, 25) == 15.0


def test_surcharge_full_percent():
    assert calculate_express_surcharge(80, surcharge_percent=100) == 80.0


def test_surcharge_zero_base():
    assert calculate_express_surcharge(0) == 0.0


def test_surcharge_zero_percent():
    assert calculate_express_surcharge(100, 0) == 0.0


def test_surcharge_rounded_to_two_decimals():
    assert calculate_express_surcharge(33.33, 33) == round(33.33 * 0.33, 2)


def test_surcharge_negative_base_returns_none():
    assert calculate_express_surcharge(-1) is None


def test_surcharge_negative_base_with_custom_percent_returns_none():
    assert calculate_express_surcharge(-50, 10) is None


def test_surcharge_none_base_raises():
    with pytest.raises(TypeError):
        calculate_express_surcharge(None)


def test_surcharge_string_base_raises():
    with pytest.raises(TypeError):
        calculate_express_surcharge("100")


def test_surcharge_string_percent_raises():
    with pytest.raises(TypeError):
        calculate_express_surcharge(100, "50")
