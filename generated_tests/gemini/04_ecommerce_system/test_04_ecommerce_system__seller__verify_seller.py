import pytest
from seller import verify_seller


def test_verify_seller_success():
    """Test successfully verifying an existing unverified seller."""
    sellers = {
        "s1": {"name": "Alice", "verified": False}
    }
    success, message = verify_seller(sellers, "s1")
    
    assert success is True
    assert message == "Seller verified"
    assert sellers["s1"]["verified"] is True


def test_verify_seller_already_verified():
    """Test verifying a seller who is already verified."""
    sellers = {
        "s1": {"name": "Alice", "verified": True}
    }
    success, message = verify_seller(sellers, "s1")
    
    assert success is True
    assert message == "Seller verified"
    assert sellers["s1"]["verified"] is True


def test_verify_seller_not_found():
    """Test attempting to verify a seller ID that does not exist."""
    sellers = {
        "s1": {"name": "Alice", "verified": False}
    }
    success, message = verify_seller(sellers, "non_existent_id")
    
    assert success is False
    assert message == "Seller not found"


def test_verify_seller_empty_dictionary():
    """Test attempting to verify a seller in an empty sellers dictionary."""
    sellers = {}
    success, message = verify_seller(sellers, "s1")
    
    assert success is False
    assert message == "Seller not found"


def test_verify_seller_none_id():
    """Test passing None as the seller_id."""
    sellers = {
        "s1": {"name": "Alice", "verified": False}
    }
    success, message = verify_seller(sellers, None)
    
    assert success is False
    assert message == "Seller not found"
