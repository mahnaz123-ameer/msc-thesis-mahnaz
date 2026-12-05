from ward import is_ward_full
import pytest


def test_ward_full():
    wards = {
        "ICU": {"occupied_beds": 10, "total_beds": 10}
    }
    assert is_ward_full(wards, "ICU") is True


def test_ward_over_capacity():
    wards = {
        "ICU": {"occupied_beds": 12, "total_beds": 10}
    }
    assert is_ward_full(wards, "ICU") is True


def test_ward_not_full():
    wards = {
        "General": {"occupied_beds": 5, "total_beds": 10}
    }
    assert is_ward_full(wards, "General") is False


def test_ward_empty():
    wards = {
        "Pediatrics": {"occupied_beds": 0, "total_beds": 15}
    }
    assert is_ward_full(wards, "Pediatrics") is False


def test_ward_id_not_found():
    wards = {
        "ICU": {"occupied_beds": 10, "total_beds": 10}
    }
    assert is_ward_full(wards, "Emergency") is False


def test_empty_wards_dictionary():
    wards = {}
    assert is_ward_full(wards, "ICU") is False
