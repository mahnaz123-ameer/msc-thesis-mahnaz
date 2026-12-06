import pytest
from inventory import get_total_reserved

def test_product_not_in_reservations():
    reservations = {
        "prod_1": {"order_1": 2, "order_2": 3}
    }
    # Product ID does not exist in the dictionary
    assert get_total_reserved(reservations, "prod_2") == 0

def test_product_with_empty_reservations():
    reservations = {
        "prod_1": {}
    }
    # Product exists, but has no reservation quantities recorded
    assert get_total_reserved(reservations, "prod_1") == 0

def test_product_with_single_reservation():
    reservations = {
        "prod_1": {"order_1": 5}
    }
    # Product has a single reservation entry
    assert get_total_reserved(reservations, "prod_1") == 5

def test_product_with_multiple_reservations():
    reservations = {
        "prod_1": {"order_1": 2, "order_2": 3, "order_3": 10}
    }
    # Product has multiple reservations, should sum them up correctly
    assert get_total_reserved(reservations, "prod_1") == 15

def test_empty_reservations_dict():
    reservations = {}
    # Entire reservations dictionary is empty
    assert get_total_reserved(reservations, "prod_1") == 0
