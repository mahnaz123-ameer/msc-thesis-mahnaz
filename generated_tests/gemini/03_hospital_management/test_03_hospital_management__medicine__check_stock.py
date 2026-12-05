import pytest
from medicine import check_stock


def test_check_stock_normal_case():
    inventory = {
        "med_001": {"name": "Aspirin", "stock": 150},
        "med_002": {"name": "Paracetamol", "stock": 75}
    }
    assert check_stock(inventory, "med_001") == 150
    assert check_stock(inventory, "med_002") == 75


def test_check_stock_zero_stock():
    inventory = {
        "med_003": {"name": "Ibuprofen", "stock": 0}
    }
    assert check_stock(inventory, "med_003") == 0


def test_check_stock_med_id_not_found():
    inventory = {
        "med_001": {"name": "Aspirin", "stock": 150}
    }
    assert check_stock(inventory, "med_999") is None


def test_check_stock_empty_inventory():
    inventory = {}
    assert check_stock(inventory, "med_001") is None


def test_check_stock_none_inputs():
    inventory = {"med_001": {"name": "Aspirin", "stock": 100}}
    assert check_stock(inventory, None) is None
    
    with pytest.raises(TypeError):
        check_stock(None, "med_001")
