import pytest
from seller import reinstate_seller

def test_reinstate_seller_success():
    """Test successfully reinstating a suspended seller."""
    sellers = {
        "s1": {"name": "Alice's Store", "active": False}
    }
    success, message = reinstate_seller(sellers, "s1")
    
    assert success is True
    assert message == "Seller reinstated"
    assert sellers["s1"]["active"] is True

def test_reinstate_seller_already_active():
    """Test reinstating a seller who is already active."""
    sellers = {
        "s1": {"name": "Alice's Store", "active": True}
    }
    success, message = reinstate_seller(sellers, "s1")
    
    assert success is True
    assert message == "Seller reinstated"
    assert sellers["s1"]["active"] is True

def test_reinstate_seller_not_found():
    """Test attempting to reinstate a seller ID that does not exist."""
    sellers = {
        "s1": {"name": "Alice's Store", "active": False}
    }
    success, message = reinstate_seller(sellers, "non_existent_id")
    
    assert success is False
    assert message == "Seller not found"

def test_reinstate_seller_empty_dictionary():
    """Test attempting to reinstate a seller in an empty sellers dictionary."""
    sellers = {}
    success, message = reinstate_seller(sellers, "s1")
    
    assert success is False
    assert message == "Seller not found"

def test_reinstate_seller_none_id():
    """Test passing None as the seller_id when it is not in the dictionary."""
    sellers = {
        "s1": {"name": "Alice's Store", "active": False}
    }
    success, message = reinstate_seller(sellers, None)
    
    assert success is False
    assert message == "Seller not found"
