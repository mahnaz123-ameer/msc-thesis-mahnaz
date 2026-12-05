import pytest
from medicine import check_stock


@pytest.fixture
def inventory():
    return {
        "M1": {"name": "Paracetamol", "stock": 120, "unit_price": 2.5, "reorder_level": 20},
        "M2": {"name": "Insulin", "stock": 0, "unit_price": 150, "reorder_level": 5},
    }


def test_check_stock_existing_medicine(inventory):
    assert check_stock(inventory, "M1") == 120


def test_check_stock_zero(inventory):
    assert check_stock(inventory, "M2") == 0


def test_check_stock_zero_is_not_none(inventory):
    assert check_stock(inventory, "M2") is not None


def test_check_stock_unknown_medicine_returns_none(inventory):
    assert check_stock(inventory, "M99") is None


def test_check_stock_empty_inventory():
    assert check_stock({}, "M1") is None


def test_check_stock_none_id(inventory):
    assert check_stock(inventory, None) is None


def test_check_stock_case_sensitive_id(inventory):
    assert check_stock(inventory, "m1") is None


def test_check_stock_reflects_updates(inventory):
    inventory["M1"]["stock"] = 5
    assert check_stock(inventory, "M1") == 5


def test_check_stock_does_not_modify_inventory(inventory):
    before = {k: dict(v) for k, v in inventory.items()}
    check_stock(inventory, "M1")
    assert inventory == before


def test_check_stock_missing_stock_key_raises_key_error():
    with pytest.raises(KeyError):
        check_stock({"M1": {"name": "X"}}, "M1")


def test_check_stock_unhashable_id_raises_type_error(inventory):
    with pytest.raises(TypeError):
        check_stock(inventory, ["M1"])
