import pytest
from fees import calculate_hostel_fee


def test_default_single_room():
    assert calculate_hostel_fee(3) == 24000


def test_single_room_explicit():
    assert calculate_hostel_fee(1, "single") == 8000


def test_double_room():
    assert calculate_hostel_fee(4, "double") == 20000


def test_dormitory_room():
    assert calculate_hostel_fee(12, room_type="dormitory") == 36000


def test_zero_months():
    assert calculate_hostel_fee(0, "double") == 0


def test_negative_months_returns_none():
    assert calculate_hostel_fee(-1) is None


def test_unknown_room_type_returns_none():
    assert calculate_hostel_fee(3, "suite") is None


def test_room_type_case_sensitive():
    assert calculate_hostel_fee(3, "Single") is None


def test_empty_room_type_returns_none():
    assert calculate_hostel_fee(3, "") is None


def test_none_room_type_returns_none():
    assert calculate_hostel_fee(3, None) is None


def test_fractional_months():
    assert calculate_hostel_fee(1.5, "double") == 7500


def test_negative_months_checked_before_room_type():
    assert calculate_hostel_fee(-2, "invalid") is None


def test_large_months():
    assert calculate_hostel_fee(1000, "dormitory") == 3000000


def test_none_months_raises_type_error():
    with pytest.raises(TypeError):
        calculate_hostel_fee(None)


def test_string_months_raises_type_error():
    with pytest.raises(TypeError):
        calculate_hostel_fee("3")


def test_unhashable_room_type_raises_type_error():
    with pytest.raises(TypeError):
        calculate_hostel_fee(3, ["single"])
