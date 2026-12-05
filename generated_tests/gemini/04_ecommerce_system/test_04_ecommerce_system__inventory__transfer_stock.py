import pytest
from inventory import transfer_stock

# Helper dummy functions/state if needed, assuming inventory is a dict or similar structure
# based on standard inventory patterns, but since we only import transfer_stock,
# we pass mock/dummy inventory objects that work with get_stock_in_warehouse,
# remove_stock, and add_stock (assumed to be defined in the inventory module).

def test_transfer_stock_success(monkeypatch):
    # Mock helper functions in the inventory module if they are called directly inside transfer_stock
    import inventory
    
    monkeypatch.setattr(inventory, "get_stock_in_warehouse", lambda inv, p_id, w: 50)
    
    removed = []
    added = []
    
    monkeypatch.setattr(inventory, "remove_stock", lambda inv, p_id, q, w: removed.append((p_id, q, w)))
    monkeypatch.setattr(inventory, "add_stock", lambda inv, p_id, q, w: added.append((p_id, q, w)))
    
    inv_mock = {}
    success, message = transfer_stock(inv_mock, "prod1", "WH1", "WH2", 20)
    
    assert success is True
    assert message == "Stock transferred"
    assert removed == [("prod1", 20, "WH1")]
    assert added == [("prod1", 20, "WH2")]


def test_transfer_stock_insufficient_stock(monkeypatch):
    import inventory
    
    monkeypatch.setattr(inventory, "get_stock_in_warehouse", lambda inv, p_id, w: 10)
    
    remove_called = []
    add_called = []
    
    monkeypatch.setattr(inventory, "remove_stock", lambda inv, p_id, q, w: remove_called.append(True))
    monkeypatch.setattr(inventory, "add_stock", lambda inv, p_id, q, w: add_called.append(True))
    
    inv_mock = {}
    success, message = transfer_stock(inv_mock, "prod1", "WH1", "WH2", 20)
    
    assert success is False
    assert message == "Insufficient stock in source warehouse"
    assert len(remove_called) == 0
    assert len(add_called) == 0


def test_transfer_stock_exact_quantity(monkeypatch):
    import inventory
    
    monkeypatch.setattr(inventory, "get_stock_in_warehouse", lambda inv, p_id, w: 15)
    
    removed = []
    added = []
    
    monkeypatch.setattr(inventory, "remove_stock", lambda inv, p_id, q, w: removed.append((p_id, q, w)))
    monkeypatch.setattr(inventory, "add_stock", lambda inv, p_id, q, w: added.append((p_id, q, w)))
    
    inv_mock = {}
    success, message = transfer_stock(inv_mock, "prod1", "WH1", "WH2", 15)
    
    assert success is True
    assert message == "Stock transferred"
    assert removed == [("prod1", 15, "WH1")]
    assert added == [("prod1", 15, "WH2")]


def test_transfer_stock_zero_quantity(monkeypatch):
    import inventory
    
    monkeypatch.setattr(inventory, "get_stock_in_warehouse", lambda inv, p_id, w: 10)
    
    removed = []
    added = []
    
    monkeypatch.setattr(inventory, "remove_stock", lambda inv, p_id, q, w: removed.append((p_id, q, w)))
    monkeypatch.setattr(inventory, "add_stock", lambda inv, p_id, q, w: added.append((p_id, q, w)))
    
    inv_mock = {}
    success, message = transfer_stock(inv_mock, "prod1", "WH1", "WH2", 0)
    
    assert success is True
    assert message == "Stock transferred"
    assert removed == [("prod1", 0, "WH1")]
    assert added == [("prod1", 0, "WH2")]
