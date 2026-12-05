import pytest
from safety import trigger_sos


def test_trigger_success():
    alerts = {}
    ok, msg = trigger_sos(alerts, "r1", "u1", "rider", (23.8, 90.4))
    assert ok is True
    assert msg == "SOS alert SOS-r1 triggered"
    assert alerts["SOS-r1"] == {
        "ride_id": "r1", "user_id": "u1",
        "user_type": "rider", "location": (23.8, 90.4),
        "status": "active", "resolved": False,
    }


def test_driver_trigger():
    alerts = {}
    trigger_sos(alerts, "r2", "d1", "driver", "Dhaka")
    assert alerts["SOS-r2"]["user_type"] == "driver"


def test_retrigger_overwrites():
    alerts = {}
    trigger_sos(alerts, "r1", "u1", "rider", "A")
    trigger_sos(alerts, "r1", "d1", "driver", "B")
    assert len(alerts) == 1
    assert alerts["SOS-r1"]["user_id"] == "d1"
    assert alerts["SOS-r1"]["location"] == "B"


def test_multiple_rides():
    alerts = {}
    trigger_sos(alerts, "r1", "u1", "rider", None)
    trigger_sos(alerts, "r2", "u2", "rider", None)
    assert set(alerts) == {"SOS-r1", "SOS-r2"}


def test_numeric_ride_id():
    alerts = {}
    ok, msg = trigger_sos(alerts, 42, "u1", "rider", None)
    assert ok is True
    assert "SOS-42" in alerts
    assert msg == "SOS alert SOS-42 triggered"


def test_empty_ride_id():
    alerts = {}
    assert trigger_sos(alerts, "", "u1", "rider", None) == (False, "Invalid SOS request")
    assert alerts == {}


def test_none_ride_id():
    assert trigger_sos({}, None, "u1", "rider", None) == (False, "Invalid SOS request")


def test_empty_user_id():
    assert trigger_sos({}, "r1", "", "rider", None) == (False, "Invalid SOS request")


def test_none_user_id():
    assert trigger_sos({}, "r1", None, "rider", None) == (False, "Invalid SOS request")


def test_zero_ride_id_invalid():
    assert trigger_sos({}, 0, "u1", "rider", None) == (False, "Invalid SOS request")


def test_none_store_raises():
    with pytest.raises(TypeError):
        trigger_sos(None, "r1", "u1", "rider", None)
