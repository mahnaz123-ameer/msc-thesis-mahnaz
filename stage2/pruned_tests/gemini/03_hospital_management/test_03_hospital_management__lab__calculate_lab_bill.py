import pytest
from lab import calculate_lab_bill


def test_single_test_bill():
    prices = {"CBC": 25, "X-Ray": 80}
    assert calculate_lab_bill(["CBC"], prices) == 25


def test_multiple_tests_bill():
    prices = {"CBC": 25, "X-Ray": 80, "MRI": 300}
    assert calculate_lab_bill(["CBC", "X-Ray", "MRI"], prices) == 405


def test_duplicate_tests_summed():
    prices = {"CBC": 25}
    assert calculate_lab_bill(["CBC", "CBC"], prices) == 50


def test_float_prices():
    prices = {"CBC": 25.5, "Lipid": 34.25}
    assert calculate_lab_bill(["CBC", "Lipid"], prices) == pytest.approx(59.75)


def test_empty_tests_returns_zero():
    assert calculate_lab_bill([], {"CBC": 25}) == 0


def test_none_tests_returns_zero():
    assert calculate_lab_bill(None, {"CBC": 25}) == 0


def test_unknown_test_returns_none():
    prices = {"CBC": 25}
    assert calculate_lab_bill(["CBC", "Unknown"], prices) is None


def test_zero_price_test():
    prices = {"FreeCheck": 0}
    assert calculate_lab_bill(["FreeCheck"], prices) == 0


def test_invalid_test_prices_none_raises():
    with pytest.raises(TypeError):
        calculate_lab_bill(["CBC"], None)


def test_invalid_tests_not_iterable_raises():
    with pytest.raises(TypeError):
        calculate_lab_bill(123, {"CBC": 25})


def test_invalid_non_numeric_price_raises():
    with pytest.raises(TypeError):
        calculate_lab_bill(["CBC"], {"CBC": "25"})
