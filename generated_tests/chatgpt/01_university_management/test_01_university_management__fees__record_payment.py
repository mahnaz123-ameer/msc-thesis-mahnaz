from fees import record_payment
import json
import pytest


def test_record_payment_01_normal_example():
    result = record_payment(payments={'STU001': {'1': 10}}, student_id='STU001', amount=1000, semester=1)
    assert type(result).__name__ == 'tuple'

def test_record_payment_02_empty_payments():
    result = record_payment(payments={}, student_id='STU001', amount=1000, semester=1)
    assert type(result).__name__ == 'tuple'

def test_record_payment_03_none_input_payments():
    with pytest.raises(TypeError):
        record_payment(payments=None, student_id='STU001', amount=1000, semester=1)

def test_record_payment_04_unmatched_key_payments():
    result = record_payment(payments={'__edge__': 1}, student_id='STU001', amount=1000, semester=1)
    assert type(result).__name__ == 'tuple'

def test_record_payment_05_empty_string_student_id():
    result = record_payment(payments={'STU001': {'1': 10}}, student_id='', amount=1000, semester=1)
    assert type(result).__name__ == 'tuple'

def test_record_payment_06_missing_value_student_id():
    result = record_payment(payments={'STU001': {'1': 10}}, student_id='__missing__', amount=1000, semester=1)
    assert type(result).__name__ == 'tuple'

def test_record_payment_07_none_input_student_id():
    result = record_payment(payments={'STU001': {'1': 10}}, student_id=None, amount=1000, semester=1)
    assert type(result).__name__ == 'tuple'

def test_record_payment_08_alternate_value_student_id():
    result = record_payment(payments={'STU001': {'1': 10}}, student_id='STU001_edge', amount=1000, semester=1)
    assert type(result).__name__ == 'tuple'

def test_record_payment_09_zero_amount():
    result = record_payment(payments={'STU001': {'1': 10}}, student_id='STU001', amount=0, semester=1)
    assert type(result).__name__ == 'tuple'

def test_record_payment_10_one_amount():
    result = record_payment(payments={'STU001': {'1': 10}}, student_id='STU001', amount=1, semester=1)
    assert type(result).__name__ == 'tuple'
