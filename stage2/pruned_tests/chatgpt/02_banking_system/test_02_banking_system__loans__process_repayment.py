from loans import process_repayment
import json
import pytest


def test_process_repayment_01_normal_example():
    result = process_repayment(loans={'LOA001': {'outstanding': 10, 'status': 'active', 'payments': []}}, loan_id='LOA001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_process_repayment_02_empty_loans():
    result = process_repayment(loans={}, loan_id='LOA001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_process_repayment_03_none_input_loans():
    with pytest.raises(TypeError):
        process_repayment(loans=None, loan_id='LOA001', amount=1000)

def test_process_repayment_04_unmatched_key_loans():
    result = process_repayment(loans={'__edge__': 1}, loan_id='LOA001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_process_repayment_05_empty_string_loan_id():
    result = process_repayment(loans={'LOA001': {'outstanding': 10, 'status': 'active', 'payments': []}}, loan_id='', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_process_repayment_06_missing_value_loan_id():
    result = process_repayment(loans={'LOA001': {'outstanding': 10, 'status': 'active', 'payments': []}}, loan_id='__missing__', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_process_repayment_07_none_input_loan_id():
    result = process_repayment(loans={'LOA001': {'outstanding': 10, 'status': 'active', 'payments': []}}, loan_id=None, amount=1000)
    assert type(result).__name__ == 'tuple'

def test_process_repayment_08_alternate_value_loan_id():
    result = process_repayment(loans={'LOA001': {'outstanding': 10, 'status': 'active', 'payments': []}}, loan_id='LOA001_edge', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_process_repayment_09_zero_amount():
    result = process_repayment(loans={'LOA001': {'outstanding': 10, 'status': 'active', 'payments': []}}, loan_id='LOA001', amount=0)
    assert type(result).__name__ == 'tuple'

def test_process_repayment_10_one_amount():
    result = process_repayment(loans={'LOA001': {'outstanding': 10, 'status': 'active', 'payments': []}}, loan_id='LOA001', amount=1)
    assert type(result).__name__ == 'tuple'
