import pytest
from lab import calculate_lab_bill


PRICES = {"CBC": 20, "LFT": 35.5, "XRAY": 100}


def test_single_test():
    assert calculate_lab_bill(["CBC"], PRICES) == 20


def test_multiple_tests():
    assert calculate_lab_bill(["CBC", "LFT", "XRAY"], PRICES) == pytest.approx(155.5)


def test_repeated_test_counted_twice():
    assert calculate_lab_bill(["CBC", "CBC"], PRICES) == 40


def test_empty_tests_returns_zero():
    assert calculate_lab_bill([], PRICES) == 0


def test_none_tests_returns_zero():
    assert calculate_lab_bill(None, PRICES) == 0


def test_empty_tests_with_empty_prices():
    assert calculate_lab_bill([], {}) == 0


def test_unknown_test_returns_none():
    assert calculate_lab_bill(["MRI"], PRICES) is None


def test_unknown_test_among_known_returns_none():
    assert calculate_lab_bill(["CBC", "MRI", "LFT"], PRICES) is None


def test_empty_prices_returns_none():
    assert calculate_lab_bill(["CBC"], {}) is None


def test_zero_price_test():
    assert calculate_lab_bill(["FREE"], {"FREE": 0}) == 0


def test_tuple_of_tests():
    assert calculate_lab_bill(("CBC", "XRAY"), PRICES) == 120


def test_none_prices_raises():
    with pytest.raises(TypeError):
        calculate_lab_bill(["CBC"], None)
