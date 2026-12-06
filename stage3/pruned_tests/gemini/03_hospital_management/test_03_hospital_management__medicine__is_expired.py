import pytest
from medicine import is_expired


def test_medicine_expired():
    """Test when the medicine's expiry date is strictly before today."""
    inventory = {
        "med_001": {"expiry_date": "2023-01-01"}
    }
    today = "2023-06-01"
    assert is_expired(inventory, "med_001", today) is True


def test_medicine_not_expired():
    """Test when the medicine's expiry date is strictly after today."""
    inventory = {
        "med_001": {"expiry_date": "2023-12-31"}
    }
    today = "2023-06-01"
    assert is_expired(inventory, "med_001", today) is False


def test_medicine_expires_today():
    """Test when the medicine expires exactly today (should not be considered expired)."""
    inventory = {
        "med_001": {"expiry_date": "2023-06-01"}
    }
    today = "2023-06-01"
    assert is_expired(inventory, "med_001", today) is False


def test_medicine_not_in_inventory():
    """Test when the med_id does not exist in the inventory (edge/invalid input)."""
    inventory = {
        "med_001": {"expiry_date": "2023-01-01"}
    }
    today = "2023-06-01"
    assert is_expired(inventory, "non_existent_med", today) is False


def test_empty_inventory():
    """Test when the inventory is empty."""
    inventory = {}
    today = "2023-06-01"
    assert is_expired(inventory, "med_001", today) is False
