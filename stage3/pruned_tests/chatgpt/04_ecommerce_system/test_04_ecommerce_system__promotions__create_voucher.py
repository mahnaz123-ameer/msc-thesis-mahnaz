from promotions import create_voucher
import json
import pytest


def test_create_voucher_01_normal_example():
    result = create_voucher(vouchers={}, code='x = 1', discount_type='percent', value=10)
    assert type(result).__name__ == 'tuple'

def test_create_voucher_02_none_input_vouchers():
    with pytest.raises(TypeError):
        create_voucher(vouchers=None, code='x = 1', discount_type='percent', value=10)

def test_create_voucher_03_unmatched_key_vouchers():
    result = create_voucher(vouchers={'__edge__': 1}, code='x = 1', discount_type='percent', value=10)
    assert type(result).__name__ == 'tuple'



def test_create_voucher_06_none_input_code():
    result = create_voucher(vouchers={}, code=None, discount_type='percent', value=10)
    assert type(result).__name__ == 'tuple'



def test_create_voucher_09_empty_string_discount_type():
    result = create_voucher(vouchers={}, code='x = 1', discount_type='', value=10)
    assert type(result).__name__ == 'tuple'

