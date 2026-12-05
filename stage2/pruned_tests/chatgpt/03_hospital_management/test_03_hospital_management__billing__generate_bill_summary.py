from billing import generate_bill_summary
import json
import pytest


def test_generate_bill_summary_01_normal_example():
    result = generate_bill_summary(patient_id='PAT001', items={'ITE001': 10})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"patient_id": "PAT001", "items": {"ITE001": 10}, "subtotal": 10, "vat": 1.5, "grand_total": 11.5}'

def test_generate_bill_summary_02_empty_string_patient_id():
    result = generate_bill_summary(patient_id='', items={'ITE001': 10})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"patient_id": "", "items": {"ITE001": 10}, "subtotal": 10, "vat": 1.5, "grand_total": 11.5}'

def test_generate_bill_summary_03_missing_value_patient_id():
    result = generate_bill_summary(patient_id='__missing__', items={'ITE001': 10})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"patient_id": "__missing__", "items": {"ITE001": 10}, "subtotal": 10, "vat": 1.5, "grand_total": 11.5}'

def test_generate_bill_summary_04_none_input_patient_id():
    result = generate_bill_summary(patient_id=None, items={'ITE001': 10})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"patient_id": null, "items": {"ITE001": 10}, "subtotal": 10, "vat": 1.5, "grand_total": 11.5}'

def test_generate_bill_summary_05_alternate_value_patient_id():
    result = generate_bill_summary(patient_id='PAT001_edge', items={'ITE001': 10})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"patient_id": "PAT001_edge", "items": {"ITE001": 10}, "subtotal": 10, "vat": 1.5, "grand_total": 11.5}'

def test_generate_bill_summary_06_empty_items():
    result = generate_bill_summary(patient_id='PAT001', items={})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"patient_id": "PAT001", "items": {}, "subtotal": 0, "vat": 0.0, "grand_total": 0}'

def test_generate_bill_summary_07_none_input_items():
    with pytest.raises(AttributeError):
        generate_bill_summary(patient_id='PAT001', items=None)

def test_generate_bill_summary_08_unmatched_key_items():
    result = generate_bill_summary(patient_id='PAT001', items={'__edge__': 1})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"patient_id": "PAT001", "items": {"__edge__": 1}, "subtotal": 1, "vat": 0.15, "grand_total": 1.15}'

def test_generate_bill_summary_09_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        generate_bill_summary(patient_id='', items=None)

def test_generate_bill_summary_10_combined_boundary_inputs():
    result = generate_bill_summary(patient_id='__missing__', items={})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"patient_id": "__missing__", "items": {}, "subtotal": 0, "vat": 0.0, "grand_total": 0}'
