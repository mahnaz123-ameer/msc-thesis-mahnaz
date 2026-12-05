import pytest
from safety import share_trip


def test_share_success():
    shared = {}
    assert share_trip(shared, "r1", "u1", "01712345678") == (True, "Trip shared with 01712345678")
    assert shared["r1"] == {"rider_id": "u1", "contact": "01712345678", "active": True}


def test_share_with_int_phone():
    shared = {}
    ok, msg = share_trip(shared, "r1", "u1", 17123456789)
    assert ok is True
    assert msg == "Trip shared with 17123456789"
    assert shared["r1"]["contact"] == 17123456789


def test_share_overwrites_existing():
    shared = {}
    share_trip(shared, "r1", "u1", "01712345678")
    share_trip(shared, "r1", "u1", "01800000000")
    assert shared["r1"]["contact"] == "01800000000"
    assert len(shared) == 1


def test_empty_ride_id():
    shared = {}
    assert share_trip(shared, "", "u1", "01712345678") == (False, "Invalid share request")
    assert shared == {}


def test_none_ride_id():
    assert share_trip({}, None, "u1", "01712345678") == (False, "Invalid share request")


def test_empty_phone():
    assert share_trip({}, "r1", "u1", "") == (False, "Invalid share request")


def test_none_phone():
    assert share_trip({}, "r1", "u1", None) == (False, "Invalid share request")


def test_short_phone():
    shared = {}
    assert share_trip(shared, "r1", "u1", "0171234567") == (False, "Invalid contact number")
    assert shared == {}


def test_long_phone():
    assert share_trip({}, "r1", "u1", "017123456789") == (False, "Invalid contact number")


def test_int_phone_leading_zero_lost():
    # int 1712345678 has only 10 digits
    assert share_trip({}, "r1", "u1", 1712345678) == (False, "Invalid contact number")


def test_rider_id_none_allowed():
    shared = {}
    ok, _ = share_trip(shared, "r1", None, "01712345678")
    assert ok is True
    assert shared["r1"]["rider_id"] is None


def test_none_store_raises():
    with pytest.raises(TypeError):
        share_trip(None, "r1", "u1", "01712345678")
