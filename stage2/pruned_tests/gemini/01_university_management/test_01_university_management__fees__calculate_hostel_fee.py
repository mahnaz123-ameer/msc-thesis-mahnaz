import pytest
from fees import calculate_hostel_fee


def test_calculate_hostel_fee_single_room_normal():
    # 5 months in a single room: 5 * 8000 = 40000
    assert calculate_hostel_fee(5, "single") == 40000


def test_calculate_hostel_fee_double_room_normal():
    # 3 months in a double room: 3 * 5000 = 15000
    assert calculate_hostel_fee(3, "double") == 15000


def test_calculate_hostel_fee_dormitory_normal():
    # 6 months in a dormitory: 6 * 3000 = 18000
    assert calculate_hostel_fee(6, "dormitory") == 18000


def test_calculate_hostel_fee_default_room_type():
    # Default room type is "single", 4 months: 4 * 8000 = 32000
    assert calculate_hostel_fee(4) == 32000


def test_calculate_hostel_fee_zero_months():
    # 0 months should return 0 regardless of room type
    assert calculate_hostel_fee(0, "single") == 0
    assert calculate_hostel_fee(0, "double") == 0
    assert calculate_hostel_fee(0, "dormitory") == 0


def test_calculate_hostel_fee_negative_months():
    # Negative months should return None
    assert calculate_hostel_fee(-1, "single") is None
    assert calculate_hostel_fee(-12, "double") is None


def test_calculate_hostel_fee_invalid_room_type():
    # Invalid room type should return None
    assert calculate_hostel_fee(5, "penthouse") is None
    assert calculate_hostel_fee(5, "") is None
    assert calculate_hostel_fee(5, "SINGLE") is None  # Case-sensitive check
