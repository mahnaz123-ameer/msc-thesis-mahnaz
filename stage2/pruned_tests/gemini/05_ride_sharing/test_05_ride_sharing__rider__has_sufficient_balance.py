import pytest
from rider import has_sufficient_balance


# Mock the helper function get_wallet_balance which is used by has_sufficient_balance.
# Since rider.py calls get_wallet_balance, we patch it in the 'rider' module namespace.
@pytest.fixture(autouse=True)
def mock_get_wallet_balance(monkeypatch):
    # Default mock implementation
    wallet_db = {
        "rider_1": 50.0,
        "rider_2": 0.0,
        "rider_3": 10.5,
    }

    def mock_balance(riders, rider_id):
        # We can either use the passed 'riders' argument or the mock database
        if isinstance(riders, dict):
            return riders.get(rider_id)
        return wallet_db.get(rider_id)

    monkeypatch.setattr("rider.get_wallet_balance", mock_balance)


def test_sufficient_balance_exact():
    """Test when the balance is exactly equal to the required amount."""
    riders = {"rider_1": 50.0}
    assert has_sufficient_balance(riders, "rider_1", 50.0) is True


def test_sufficient_balance_more():
    """Test when the balance is greater than the required amount."""
    riders = {"rider_1": 50.0}
    assert has_sufficient_balance(riders, "rider_1", 30.0) is True


def test_insufficient_balance():
    """Test when the balance is less than the required amount."""
    riders = {"rider_3": 10.5}
    assert has_sufficient_balance(riders, "rider_3", 15.0) is False


def test_zero_balance_zero_amount():
    """Test edge case where balance and amount are both zero."""
    riders = {"rider_2": 0.0}
    assert has_sufficient_balance(riders, "rider_2", 0.0) is True


def test_zero_balance_positive_amount():
    """Test edge case where balance is zero but amount is positive."""
    riders = {"rider_2": 0.0}
    assert has_sufficient_balance(riders, "rider_2", 5.0) is False


def test_rider_not_found(monkeypatch):
    """Test when the rider does not exist (balance is None)."""
    # Override the mock to return None for unknown riders
    monkeypatch.setattr("rider.get_wallet_balance", lambda riders, r_id: None)
    riders = {}
    assert has_sufficient_balance(riders, "unknown_rider", 10.0) is False


def test_negative_amount():
    """Test with a negative required amount (edge case)."""
    riders = {"rider_2": 0.0}
    assert has_sufficient_balance(riders, "rider_2", -5.0) is True


def test_negative_balance():
    """Test when rider has a negative balance (debt)."""
    riders = {"rider_debt": -10.0}
    assert has_sufficient_balance(riders, "rider_debt", 0.0) is False
