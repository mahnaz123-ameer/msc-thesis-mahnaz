import pytest
from medicine import get_medicines_by_category


def test_get_medicines_by_category_normal():
    inventory = {
        "M1": {"name": "Amoxicillin", "category": "Antibiotic"},
        "M2": {"name": "Paracetamol", "category": "Painkiller"},
        "M3": {"name": "Azithromycin", "category": "Antibiotic"},
    }
    result = get_medicines_by_category(inventory, "Antibiotic")
    assert result == {
        "M1": {"name": "Amoxicillin", "category": "Antibiotic"},
        "M3": {"name": "Azithromycin", "category": "Antibiotic"},
    }


def test_get_medicines_by_category_case_insensitive():
    inventory = {
        "M1": {"name": "Amoxicillin", "category": "Antibiotic"},
    }
    assert get_medicines_by_category(inventory, "aNtIbIoTiC") == inventory


def test_get_medicines_by_category_no_match():
    inventory = {
        "M1": {"name": "Paracetamol", "category": "Painkiller"},
    }
    assert get_medicines_by_category(inventory, "Vitamin") == {}


def test_get_medicines_by_category_empty_inventory_and_empty_category():
    assert get_medicines_by_category({}, "Painkiller") == {}
    inventory = {"M1": {"name": "Unknown", "category": ""}}
    assert get_medicines_by_category(inventory, "") == inventory


def test_get_medicines_by_category_invalid_inputs():
    with pytest.raises(AttributeError):
        get_medicines_by_category(None, "Painkiller")
    with pytest.raises(AttributeError):
        get_medicines_by_category({"M1": {"category": "Painkiller"}}, None)
    with pytest.raises(KeyError):
        get_medicines_by_category({"M1": {"name": "Paracetamol"}}, "Painkiller")
