import pytest
from safety import flag_ride


def test_flag_ride_returns_success():
    flagged = {}
    assert flag_ride(flagged, "R1", "Rash driving", "U1") == (True, "Ride flagged for review")


def test_flag_ride_stores_entry():
    flagged = {}
    flag_ride(flagged, "R1", "Rash driving", "U1")
    assert flagged["R1"] == {"reason": "Rash driving", "flagged_by": "U1", "reviewed": False}


def test_flag_multiple_rides():
    flagged = {}
    flag_ride(flagged, "R1", "a", "U1")
    flag_ride(flagged, "R2", "b", "D1")
    assert set(flagged) == {"R1", "R2"}


def test_flag_same_ride_overwrites_previous():
    flagged = {}
    flag_ride(flagged, "R1", "first", "U1")
    flagged["R1"]["reviewed"] = True
    flag_ride(flagged, "R1", "second", "D1")
    assert flagged["R1"] == {"reason": "second", "flagged_by": "D1", "reviewed": False}


def test_flag_ride_with_empty_reason():
    flagged = {}
    assert flag_ride(flagged, "R1", "", "U1")[0] is True
    assert flagged["R1"]["reason"] == ""


def test_flag_ride_with_none_flagged_by():
    flagged = {}
    flag_ride(flagged, "R1", "reason", None)
    assert flagged["R1"]["flagged_by"] is None


def test_flag_ride_integer_id():
    flagged = {}
    assert flag_ride(flagged, 101, "r", "U1")[0] is True
    assert 101 in flagged


def test_flag_ride_empty_string_id_rejected():
    flagged = {}
    assert flag_ride(flagged, "", "r", "U1") == (False, "Invalid ride ID")
    assert flagged == {}


def test_flag_ride_none_id_rejected():
    flagged = {}
    assert flag_ride(flagged, None, "r", "U1") == (False, "Invalid ride ID")
    assert flagged == {}


def test_flag_ride_zero_id_rejected():
    flagged = {}
    assert flag_ride(flagged, 0, "r", "U1") == (False, "Invalid ride ID")


def test_flag_ride_whitespace_id_accepted():
    flagged = {}
    assert flag_ride(flagged, " ", "r", "U1")[0] is True


def test_flag_ride_none_container_raises_type_error():
    with pytest.raises(TypeError):
        flag_ride(None, "R1", "r", "U1")


def test_flag_ride_unhashable_id_raises_type_error():
    with pytest.raises(TypeError):
        flag_ride({}, ["R1"], "r", "U1")
