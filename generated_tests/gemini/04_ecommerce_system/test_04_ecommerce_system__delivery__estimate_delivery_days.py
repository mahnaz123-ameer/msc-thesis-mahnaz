import pytest
from delivery import estimate_delivery_days

def test_estimate_delivery_days_standard_known_zones():
    # Test standard delivery for known zones in the dictionary
    assert estimate_delivery_days("dhaka", is_express=False) == 1
    assert estimate_delivery_days("chittagong", is_express=False) == 2
    assert estimate_delivery_days("sylhet", is_express=False) == 3
    assert estimate_delivery_days("other", is_express=False) == 4
    assert estimate_delivery_days("international", is_express=False) == 14

def test_estimate_delivery_days_express_known_zones():
    # Test express delivery for known zones (days // 2, with a minimum of 1)
    assert estimate_delivery_days("dhaka", is_express=True) == 1  # max(1, 1 // 2) -> max(1, 0) = 1
    assert estimate_delivery_days("chittagong", is_express=True) == 1  # max(1, 2 // 2) -> max(1, 1) = 1
    assert estimate_delivery_days("sylhet", is_express=True) == 1  # max(1, 3 // 2) -> max(1, 1) = 1
    assert estimate_delivery_days("other", is_express=True) == 2  # max(1, 4 // 2) -> max(1, 2) = 2
    assert estimate_delivery_days("international", is_express=True) == 7  # max(1, 14 // 2) -> max(1, 7) = 7

def test_estimate_delivery_days_case_sensitivity():
    # Since the dictionary keys are lowercase, uppercase or mixed-case strings should fallback to "other" (default 5 days)
    assert estimate_delivery_days("DHAKA", is_express=False) == 5
    assert estimate_delivery_days("Chittagong", is_express=False) == 5

def test_estimate_delivery_days_unknown_zone():
    # Test fallback to default (5 days) for standard and express (5 // 2 = 2)
    assert estimate_delivery_days("unknown_zone", is_express=False) == 5
    assert estimate_delivery_days("unknown_zone", is_express=True) == 2

def test_estimate_delivery_days_empty_string_zone():
    # Test empty string as zone
    assert estimate_delivery_days("", is_express=False) == 5
    assert estimate_delivery_days("", is_express=True) == 2

def test_estimate_delivery_days_invalid_zone_type():
    # Test passing invalid types (like None or integer) for zone, relying on dict .get() behavior
    assert estimate_delivery_days(None, is_express=False) == 5
    assert estimate_delivery_days(123, is_express=True) == 2
