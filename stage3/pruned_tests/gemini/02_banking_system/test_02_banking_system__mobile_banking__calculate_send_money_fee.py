import pytest
from mobile_banking import calculate_send_money_fee

def test_zero_amount():
    """Test that amount equal to 0 returns None."""
    assert calculate_send_money_fee(0) is None

def test_negative_amount():
    """Test that negative amounts return None."""
    assert calculate_send_money_fee(-100) is None
    assert calculate_send_money_fee(-0.01) is None

def test_fee_tier_1_lower_bound():
    """Test small positive amount (edge case above 0)."""
    assert calculate_send_money_fee(0.01) == 5

def test_fee_tier_1_middle():
    """Test amount well within the first tier (<= 1000)."""
    assert calculate_send_money_fee(500) == 5

def test_fee_tier_1_upper_bound():
    """Test exact upper boundary of the first tier."""
    assert calculate_send_money_fee(1000) == 5

def test_fee_tier_2_lower_bound():
    """Test amount just above the first tier threshold."""
    assert calculate_send_money_fee(1000.01) == 10

def test_fee_tier_2_middle():
    """Test amount within the second tier (1000 < amount <= 5000)."""
    assert calculate_send_money_fee(3000) == 10

def test_fee_tier_2_upper_bound():
    """Test exact upper boundary of the second tier."""
    assert calculate_send_money_fee(5000) == 10

def test_fee_tier_3_lower_bound():
    """Test amount just above the second tier threshold."""
    assert calculate_send_money_fee(5000.01) == 15

def test_fee_tier_3_middle():
    """Test amount within the third tier (5000 < amount <= 10000)."""
    assert calculate_send_money_fee(7500) == 15

def test_fee_tier_3_upper_bound():
    """Test exact upper boundary of the third tier."""
    assert calculate_send_money_fee(10000) == 15

def test_fee_tier_4_above_limit():
    """Test amounts strictly greater than 10000 (fourth tier)."""
    assert calculate_send_money_fee(10000.01) == 20
    assert calculate_send_money_fee(50000) == 20
    assert calculate_send_money_fee(1000000) == 20
