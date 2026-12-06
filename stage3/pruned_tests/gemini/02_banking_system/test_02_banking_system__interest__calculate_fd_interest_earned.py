import pytest
from interest import calculate_fd_interest_earned

def test_calculate_fd_interest_earned_quarterly(monkeypatch, mocker):
    # Mock calculate_fixed_deposit_maturity to return principal + interest
    import interest
    monkeypatch.setattr(interest, "calculate_fixed_deposit_maturity", lambda p, r, y, c: p * 1.1)
    
    result = calculate_fd_interest_earned(1000, 5.0, 2, "quarterly")
    assert result == 100.0

def test_calculate_fd_interest_earned_monthly(monkeypatch):
    import interest
    monkeypatch.setattr(interest, "calculate_fixed_deposit_maturity", lambda p, r, y, c: p + 50.555)
    
    result = calculate_fd_interest_earned(1000, 5.0, 1, "monthly")
    assert result == 50.56

def test_calculate_fd_interest_earned_none_maturity(monkeypatch):
    import interest
    monkeypatch.setattr(interest, "calculate_fixed_deposit_maturity", lambda p, r, y, c: None)
    
    result = calculate_fd_interest_earned(-1000, 5.0, 1, "quarterly")
    assert result is None

def test_calculate_fd_interest_earned_zero_interest(monkeypatch):
    import interest
    monkeypatch.setattr(interest, "calculate_fixed_deposit_maturity", lambda p, r, y, c: p)
    
    result = calculate_fd_interest_earned(5000, 0.0, 3, "annually")
    assert result == 0.0
