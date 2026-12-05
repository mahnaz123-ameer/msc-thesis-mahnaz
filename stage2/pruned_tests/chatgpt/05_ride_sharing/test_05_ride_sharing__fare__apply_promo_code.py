from fare import apply_promo_code
import json
import pytest


def test_apply_promo_code_01_normal_example():
    result = apply_promo_code(fare=120, code='x = 1', promo_codes={'x = 1': {'value': 10, 'type': 'percent', 'active': True, 'min_fare': 120, 'max_discount': 10}})
    assert type(result).__name__ == 'tuple'

def test_apply_promo_code_02_zero_fare():
    result = apply_promo_code(fare=0, code='x = 1', promo_codes={'x = 1': {'value': 10, 'type': 'percent', 'active': True, 'min_fare': 120, 'max_discount': 10}})
    assert type(result).__name__ == 'tuple'

def test_apply_promo_code_03_one_fare():
    result = apply_promo_code(fare=1, code='x = 1', promo_codes={'x = 1': {'value': 10, 'type': 'percent', 'active': True, 'min_fare': 120, 'max_discount': 10}})
    assert type(result).__name__ == 'tuple'

def test_apply_promo_code_04_fare():
    result = apply_promo_code(fare=10, code='x = 1', promo_codes={'x = 1': {'value': 10, 'type': 'percent', 'active': True, 'min_fare': 120, 'max_discount': 10}})
    assert type(result).__name__ == 'tuple'

def test_apply_promo_code_05_fare():
    result = apply_promo_code(fare=100, code='x = 1', promo_codes={'x = 1': {'value': 10, 'type': 'percent', 'active': True, 'min_fare': 120, 'max_discount': 10}})
    assert type(result).__name__ == 'tuple'

def test_apply_promo_code_06_negative_fare():
    result = apply_promo_code(fare=-1, code='x = 1', promo_codes={'x = 1': {'value': 10, 'type': 'percent', 'active': True, 'min_fare': 120, 'max_discount': 10}})
    assert type(result).__name__ == 'tuple'

def test_apply_promo_code_07_lower_boundary_fare():
    result = apply_promo_code(fare=119, code='x = 1', promo_codes={'x = 1': {'value': 10, 'type': 'percent', 'active': True, 'min_fare': 120, 'max_discount': 10}})
    assert type(result).__name__ == 'tuple'

def test_apply_promo_code_08_upper_boundary_fare():
    result = apply_promo_code(fare=121, code='x = 1', promo_codes={'x = 1': {'value': 10, 'type': 'percent', 'active': True, 'min_fare': 120, 'max_discount': 10}})
    assert type(result).__name__ == 'tuple'

def test_apply_promo_code_09_empty_string_code():
    result = apply_promo_code(fare=120, code='', promo_codes={'x = 1': {'value': 10, 'type': 'percent', 'active': True, 'min_fare': 120, 'max_discount': 10}})
    assert type(result).__name__ == 'tuple'

def test_apply_promo_code_10_missing_value_code():
    result = apply_promo_code(fare=120, code='__missing__', promo_codes={'x = 1': {'value': 10, 'type': 'percent', 'active': True, 'min_fare': 120, 'max_discount': 10}})
    assert type(result).__name__ == 'tuple'
