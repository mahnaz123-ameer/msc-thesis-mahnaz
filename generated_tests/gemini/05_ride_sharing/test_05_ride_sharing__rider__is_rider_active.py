import pytest
from rider import is_rider_active


def test_rider_active_true():
    riders = {
        1: {"active": True},
        2: {"active": False}
    }
    assert is_rider_active(riders, 1) is True


def test_rider_active_false():
    riders = {
        1: {"active": True},
        2: {"active": False}
    }
    assert is_rider_active(riders, 2) is False


def test_rider_not_found():
    riders = {
        1: {"active": True}
    }
    assert is_rider_active(riders, 999) is False


def test_empty_riders_dictionary():
    riders = {}
    assert is_rider_active(riders, 1) is False


def test_invalid_rider_id_type():
    riders = {
        "1": {"active": True}
    }
    # Passing an integer when keys are strings
    assert is_rider_active(riders, 1) is False
