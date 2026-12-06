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






def test_ward_id_not_found():
    wards = {
        "ICU": {"occupied_beds": 10, "total_beds": 10}
    }
    assert is_ward_full(wards, "Emergency") is False


def test_empty_wards_dictionary():
    wards = {}
    assert is_ward_full(wards, "ICU") is False
