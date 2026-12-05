import pytest
from safety import trigger_sos


def test_trigger_sos_normal():
    alerts = {}
    ok, msg = trigger_sos(alerts, "R1", "U1", "rider", (23.81, 90.41))
    assert ok is True
    assert msg == "SOS alert SOS-R1 triggered"
    assert alerts["SOS-R1"] == {
        "ride_id": "R1",
        "user_id": "U1",
        "user_type": "rider",
        "location": (23.81, 90.41),
        "status": "active",
        "resolved": False,
    }


@pytest.mark.parametrize("ride_id,user_id", [("", "U1"), (None, "U1"), ("R1", ""), ("R1", None)])
def test_trigger_sos_invalid_request(ride_id, user_id):
    alerts = {}
    ok, msg = trigger_sos(alerts, ride_id, user_id, "driver", "Dhaka")
    assert ok is False
    assert msg == "Invalid SOS request"
    assert alerts == {}
