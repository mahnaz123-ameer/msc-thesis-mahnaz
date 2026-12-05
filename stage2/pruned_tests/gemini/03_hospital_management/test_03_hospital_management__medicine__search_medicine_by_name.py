import pytest
from medicine import search_medicine_by_name


def test_search_medicine_by_name_normal():
    inventory = {
        "M1": {"name": "Paracetamol 500mg"},
        "M2": {"name": "Ibuprofen 400mg"},
        "M3": {"name": "Paracetamol Syrup"},
    }
    result = search_medicine_by_name(inventory, "Paracetamol")
    assert result == {
        "M1": {"name": "Paracetamol 500mg"},
        "M3": {"name": "Paracetamol Syrup"},
    }


def test_search_medicine_by_name_case_insensitive_and_partial():
    inventory = {
        "M1": {"name": "Amoxicillin"},
        "M2": {"name": "Ibuprofen"},
    }
    assert search_medicine_by_name(inventory, "MOX") == {
        "M1": {"name": "Amoxicillin"}
    }


def test_search_medicine_by_name_no_match_and_empty():
    inventory = {"M1": {"name": "Amoxicillin"}}
    assert search_medicine_by_name(inventory, "Aspirin") == {}
    assert search_medicine_by_name(inventory, "") == inventory
    assert search_medicine_by_name({}, "Amoxicillin") == {}


def test_search_medicine_by_name_invalid_inputs():
    with pytest.raises(AttributeError):
        search_medicine_by_name({}, None)
    with pytest.raises(AttributeError):
        search_medicine_by_name(None, "Para")
    with pytest.raises(KeyError):
        search_medicine_by_name({"M1": {"category": "Painkiller"}}, "Para")
