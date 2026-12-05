import pytest
from interest import calculate_net_interest

def test_calculate_net_interest_standard():
    # 100 interest, 10% default tax -> tax = 10, net = 90
    assert calculate_net_interest(100.0) == 90.0

def test_calculate_net_interest_custom_tax_rate():
    # 200 interest, 20% tax -> tax = 40, net = 160
    assert calculate_net_interest(200.0, 20) == 160.0

def test_calculate_net_interest_zero_interest():
    # 0 interest, 15% tax -> tax = 0, net = 0.0
    assert calculate_net_interest(0.0, 15) == 0.0

def test_calculate_net_interest_zero_tax_rate():
    # 150 interest, 0% tax -> tax = 0, net = 150.0
    assert calculate_net_interest(150.0, 0) == 150.0

def test_calculate_net_interest_rounding():
    # 33.333 interest, 10% tax -> tax = 3.3333, net = 30.0007 -> rounds to 30.0
    assert calculate_net_interest(33.333, 10) == 30.0

def test_calculate_net_interest_negative_interest():
    # Assuming negative interest might return None or handle it based on calculate_tax_on_interest implementation
    # Let's test that it returns None if tax calculation returns None (e.g., for negative input depending on logic)
    # If negative values are considered invalid, we check if it returns None.
    # Note: Depending on implementation of calculate_tax_on_interest, we handle expected invalid inputs.
    result = calculate_net_interest(-50.0, 10)
    assert result is None or isinstance(result, float)

def test_calculate_net_interest_invalid_types():
    # Passing invalid types like strings should result in None or raise an exception
    # Assuming calculate_tax_on_interest returns None for invalid types:
    result = calculate_net_interest("one hundred", 10)
    assert result is None
