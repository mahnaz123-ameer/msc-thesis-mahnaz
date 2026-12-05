import pytest
from safety import get_active_sos_alerts


def test_get_active_sos_alerts_normal():
    alerts = {
        "SOS-1": {"resolved": False},
        "SOS-2": {"resolved": True},
        "SOS-3": {"resolved": False},
    }
    res = get_active_sos_alerts(alerts)
    assert set(res.keys()) == {"SOS-1", "SOS-3"}


def test_get_active_sos_alerts_empty_and_all_resolved():
    assert get_active_sos_alerts({}) == {}
    assert get_active_sos_alerts({"SOS-1": {"resolved": True}}) == {}


def test_get_active_sos_alerts_invalid_raises():
    with pytest.raises(AttributeError):
        get_active_sos_alerts(None)
