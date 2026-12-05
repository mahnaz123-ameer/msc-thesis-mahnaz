import pytest
from billing import generate_bill_summary


def test_basic_summary_structure():
    result = generate_bill_summary("P1", {"consultation": 100, "medicine": 200})
    assert set(result.keys()) == {"patient_id", "items", "subtotal", "vat", "grand_total"}


def test_basic_summary_values():
    items = {"consultation": 100, "medicine": 200}
    result = generate_bill_summary("P1", items)
    assert result["patient_id"] == "P1"
    assert result["items"] is items
    assert result["subtotal"] == 300
    assert result["vat"] == 45.0
    assert result["grand_total"] == 345.0


def test_empty_items():
    result = generate_bill_summary("P2", {})
    assert result["subtotal"] == 0
    assert result["vat"] == 0.0
    assert result["grand_total"] == 0.0


def test_none_values_ignored():
    result = generate_bill_summary("P1", {"a": 100, "b": None})
    assert result["subtotal"] == 100
    assert result["vat"] == 15.0
    assert result["grand_total"] == 115.0


def test_negative_values_ignored():
    result = generate_bill_summary("P1", {"a": 1000, "refund": -500})
    assert result["subtotal"] == 1000
    assert result["grand_total"] == 1150.0


def test_zero_values_included():
    result = generate_bill_summary("P1", {"a": 0, "b": 0})
    assert result["subtotal"] == 0
    assert result["grand_total"] == 0


def test_float_values_rounded():
    result = generate_bill_summary("P1", {"a": 10.111, "b": 20.222})
    assert result["subtotal"] == 30.33
    assert result["vat"] == round(30.333 * 0.15, 2)


def test_grand_total_equals_subtotal_plus_vat():
    result = generate_bill_summary("P1", {"a": 1234.56, "b": 789.01})
    assert result["grand_total"] == pytest.approx(result["subtotal"] + result["vat"], abs=0.01)


def test_patient_id_any_type():
    assert generate_bill_summary(42, {})["patient_id"] == 42
    assert generate_bill_summary(None, {})["patient_id"] is None


def test_items_not_modified():
    items = {"a": 100, "b": None, "c": -5}
    generate_bill_summary("P1", items)
    assert items == {"a": 100, "b": None, "c": -5}


def test_string_value_raises_type_error():
    with pytest.raises(TypeError):
        generate_bill_summary("P1", {"a": "100"})


def test_none_items_raises_attribute_error():
    with pytest.raises(AttributeError):
        generate_bill_summary("P1", None)
