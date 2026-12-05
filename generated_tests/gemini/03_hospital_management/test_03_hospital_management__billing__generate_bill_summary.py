import pytest
from billing import generate_bill_summary


def test_normal_bill_summary():
    items = {"room": 1000, "lab": 500}
    summary = generate_bill_summary("P001", items)
    assert summary == {
        "patient_id": "P001",
        "items": items,
        "subtotal": 1500,
        "vat": 225.0,
        "grand_total": 1725.0,
    }


def test_empty_items():
    summary = generate_bill_summary("P002", {})
    assert summary == {
        "patient_id": "P002",
        "items": {},
        "subtotal": 0,
        "vat": 0.0,
        "grand_total": 0.0,
    }


def test_zero_value_item():
    items = {"consultation": 0}
    summary = generate_bill_summary("P003", items)
    assert summary["subtotal"] == 0
    assert summary["vat"] == 0.0
    assert summary["grand_total"] == 0.0


def test_float_items_rounding():
    items = {"meds": 123.45, "lab": 67.89}
    summary = generate_bill_summary("P004", items)
    assert summary["subtotal"] == 191.34
    assert summary["vat"] == 28.7
    assert summary["grand_total"] == 220.04


def test_ignores_negative_and_none_values():
    items = {"room": 200, "discount": -50, "pending": None}
    summary = generate_bill_summary("P005", items)
    assert summary["subtotal"] == 200
    assert summary["vat"] == 30.0
    assert summary["grand_total"] == 230.0


def test_all_invalid_item_values():
    items = {"discount": -10, "pending": None}
    summary = generate_bill_summary("P006", items)
    assert summary["subtotal"] == 0
    assert summary["vat"] == 0.0
    assert summary["grand_total"] == 0.0


def test_non_dict_items_raises_attribute_error():
    with pytest.raises(AttributeError):
        generate_bill_summary("P007", None)
