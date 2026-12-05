import pytest
from ward import get_available_beds


def test_get_available_beds_normal():
    # Normal case: available beds = total - occupied
    wards = {
        "ICU": {"total_beds": 10, "occupied_beds": 4},
        "General": {"total_beds": 50, "occupied_beds": 45},
    }
    assert get_available_beds(wards, "ICU") == 6
    assert get_available_beds(wards, "General") == 5


def test_get_available_beds_zero_available():
    # Edge case: all beds occupied
    wards = {
        "Emergency": {"total_beds": 20, "occupied_beds": 20}
    }
    assert get_available_beds(wards, "Emergency") == 0


def test_get_available_beds_none_occupied():
    # Edge case: no beds occupied
    wards = {
        "Pediatrics": {"total_beds": 15, "occupied_beds": 0}
    }
    assert get_available_beds(wards, "Pediatrics") == 15


def test_get_available_beds_ward_not_found():
    # Invalid input: ward_id does not exist in wards
    wards = {
        "ICU": {"total_beds": 10, "occupied_beds": 4}
    }
    assert get_available_beds(wards, "Maternity") == 0


def test_get_available_beds_empty_wards():
    # Invalid input: empty wards dictionary
    wards = {}
    assert get_available_beds(wards, "ICU") == 0


def test_get_available_beds_negative_result_edge_case():
    # Edge case: over-occupied (more occupied than total, if data is inconsistent)
    wards = {
        "Isolation": {"total_beds": 5, "occupied_beds": 7}
    }
    assert get_available_beds(wards, "Isolation") == -2
