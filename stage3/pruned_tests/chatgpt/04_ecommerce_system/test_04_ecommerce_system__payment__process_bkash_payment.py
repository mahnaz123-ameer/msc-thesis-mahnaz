from payment import process_bkash_payment
import json
import pytest


def test_process_bkash_payment_01_normal_example():
    result = process_bkash_payment(payments={}, payment_id='PAY001', order_id='ORD001', amount=1000, phone='01700000000')
    assert type(result).__name__ == 'tuple'

def test_process_bkash_payment_02_none_input_payments():
    with pytest.raises(TypeError):
        process_bkash_payment(payments=None, payment_id='PAY001', order_id='ORD001', amount=1000, phone='01700000000')

def test_process_bkash_payment_03_unmatched_key_payments():
    result = process_bkash_payment(payments={'__edge__': 1}, payment_id='PAY001', order_id='ORD001', amount=1000, phone='01700000000')
    assert type(result).__name__ == 'tuple'



def test_process_bkash_payment_06_none_input_payment_id():
    result = process_bkash_payment(payments={}, payment_id=None, order_id='ORD001', amount=1000, phone='01700000000')
    assert type(result).__name__ == 'tuple'




def test_process_bkash_payment_10_none_input_order_id():
    result = process_bkash_payment(payments={}, payment_id='PAY001', order_id=None, amount=1000, phone='01700000000')
    assert type(result).__name__ == 'tuple'
