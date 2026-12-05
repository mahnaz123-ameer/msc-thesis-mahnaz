import pytest
from safety import share_trip


def test_share_trip_normal():
    trips = {}
    ok, msg = share_trip(trips, "R1", "U1", "01712345678")
    assert ok is True
    assert msg == "Trip shared with 01712345678"
    assert trips["R1"] == {"rider_id": "U1", "contact": "01712345678", "active": True}


@pytest.mark.parametrize("ride_id,phone", [("", "01712345678"), (None, "01712345678"), ("R1", ""), ("R1", None)])
def test_share_trip_missing_fields(ride_id, phone):
    trips = {}
    ok, msg = share_trip(trips, ride_id, "U1", phone)
    assert ok is False
    assert msg == "Invalid share request"
    assert trips == {}


@pytest.mark.parametrize("bad_phone", ["0171234567", "017123456789", "123"])
def test_share_trip_invalid_phone_length(bad_phone):
    trips = {}
    ok, msg = share_trip(trips, "R1", "U1", bad_phone)
    assert ok is False
    assert msg == "Invalid contact number"
    assert trips == {}
