from cart import apply_coupon
import json
import pytest


def test_apply_coupon_01_normal_example():
    result = apply_coupon(subtotal=10, coupon_code='x = 1', coupons={'x = 1': {'value': 10, 'type': 'percent', 'active': True, 'min_order': 10, 'max_discount': 10}})
    assert type(result).__name__ == 'tuple'

def test_apply_coupon_02_zero_subtotal():
    result = apply_coupon(subtotal=0, coupon_code='x = 1', coupons={'x = 1': {'value': 10, 'type': 'percent', 'active': True, 'min_order': 10, 'max_discount': 10}})
    assert type(result).__name__ == 'tuple'

def test_apply_coupon_03_one_subtotal():
    result = apply_coupon(subtotal=1, coupon_code='x = 1', coupons={'x = 1': {'value': 10, 'type': 'percent', 'active': True, 'min_order': 10, 'max_discount': 10}})
    assert type(result).__name__ == 'tuple'

def test_apply_coupon_04_subtotal():
    result = apply_coupon(subtotal=100, coupon_code='x = 1', coupons={'x = 1': {'value': 10, 'type': 'percent', 'active': True, 'min_order': 10, 'max_discount': 10}})
    assert type(result).__name__ == 'tuple'

def test_apply_coupon_05_negative_subtotal():
    result = apply_coupon(subtotal=-1, coupon_code='x = 1', coupons={'x = 1': {'value': 10, 'type': 'percent', 'active': True, 'min_order': 10, 'max_discount': 10}})
    assert type(result).__name__ == 'tuple'

def test_apply_coupon_06_lower_boundary_subtotal():
    result = apply_coupon(subtotal=9, coupon_code='x = 1', coupons={'x = 1': {'value': 10, 'type': 'percent', 'active': True, 'min_order': 10, 'max_discount': 10}})
    assert type(result).__name__ == 'tuple'

def test_apply_coupon_07_upper_boundary_subtotal():
    result = apply_coupon(subtotal=11, coupon_code='x = 1', coupons={'x = 1': {'value': 10, 'type': 'percent', 'active': True, 'min_order': 10, 'max_discount': 10}})
    assert type(result).__name__ == 'tuple'

def test_apply_coupon_08_empty_string_coupon_code():
    result = apply_coupon(subtotal=10, coupon_code='', coupons={'x = 1': {'value': 10, 'type': 'percent', 'active': True, 'min_order': 10, 'max_discount': 10}})
    assert type(result).__name__ == 'tuple'

def test_apply_coupon_09_missing_value_coupon_code():
    result = apply_coupon(subtotal=10, coupon_code='__missing__', coupons={'x = 1': {'value': 10, 'type': 'percent', 'active': True, 'min_order': 10, 'max_discount': 10}})
    assert type(result).__name__ == 'tuple'

def test_apply_coupon_10_none_input_coupon_code():
    result = apply_coupon(subtotal=10, coupon_code=None, coupons={'x = 1': {'value': 10, 'type': 'percent', 'active': True, 'min_order': 10, 'max_discount': 10}})
    assert type(result).__name__ == 'tuple'
