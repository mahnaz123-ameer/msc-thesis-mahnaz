import pytest
from safety import get_active_sos_alerts


def make_alerts():
    return {
        "SOS-r1": {"ride_id": "r1", "resolved": False},
        "SOS-r2": {"ride_id": "r2", "resolved": True},
        "SOS-r3": {"ride_id": "r3", "resolved": False},
    }


def test_returns_unresolved():
    assert set(get_active_sos_alerts(make_alerts())) == {"SOS-r1", "SOS-r3"}


def test_empty():
    assert get_active_sos_alerts({}) == {}


def test_all_resolved():
    alerts = {"a": {"resolved": True}, "b": {"resolved": True}}
    assert get_active_sos_alerts(alerts) == {}


def test_all_unresolved():
    alerts = {"a": {"resolved": False}}
    assert get_active_sos_alerts(alerts) == alerts


def test_values_same_objects():
    alerts = make_alerts()
    assert get_active_sos_alerts(alerts)["SOS-r1"] is alerts["SOS-r1"]


def test_falsy_resolved_values_treated_active():
    alerts = {"a": {"resolved": 0}, "b": {"resolved": None}, "c": {"resolved": 1}}
    assert set(get_active_sos_alerts(alerts)) == {"a", "b"}


def test_input_not_modified():
    alerts = make_alerts()
    get_active_sos_alerts(alerts)
    assert len(alerts) == 3


def test_missing_resolved_raises():
    with pytest.raises(KeyError):
        get_active_sos_alerts({"a": {"ride_id": "r1"}})


def test_none_raises():
    with pytest.raises(AttributeError):
        get_active_sos_alerts(None)
