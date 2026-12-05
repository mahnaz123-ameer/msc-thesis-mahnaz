import pytest
from safety import resolve_sos


@pytest.fixture
def alerts():
    return {
        "A1": {"ride_id": "R1", "resolved": False, "status": "active"},
        "A2": {"ride_id": "R2", "resolved": False, "status": "active"},
    }


def test_resolve_returns_success(alerts):
    assert resolve_sos(alerts, "A1", "Handled") == (True, "SOS resolved")


def test_resolve_updates_fields(alerts):
    resolve_sos(alerts, "A1", "Police contacted")
    assert alerts["A1"]["resolved"] is True
    assert alerts["A1"]["status"] == "resolved"
    assert alerts["A1"]["resolution"] == "Police contacted"


def test_resolve_default_note_is_empty(alerts):
    resolve_sos(alerts, "A1")
    assert alerts["A1"]["resolution"] == ""


def test_resolve_keeps_other_fields(alerts):
    resolve_sos(alerts, "A1")
    assert alerts["A1"]["ride_id"] == "R1"


def test_resolve_does_not_affect_other_alerts(alerts):
    resolve_sos(alerts, "A1")
    assert alerts["A2"]["resolved"] is False
    assert alerts["A2"]["status"] == "active"


def test_resolve_twice_overwrites_note(alerts):
    resolve_sos(alerts, "A1", "first")
    assert resolve_sos(alerts, "A1", "second") == (True, "SOS resolved")
    assert alerts["A1"]["resolution"] == "second"


def test_resolve_alert_with_empty_record():
    alerts = {"A1": {}}
    resolve_sos(alerts, "A1", "ok")
    assert alerts["A1"] == {"resolved": True, "status": "resolved", "resolution": "ok"}


def test_resolve_with_none_note(alerts):
    resolve_sos(alerts, "A1", None)
    assert alerts["A1"]["resolution"] is None


def test_resolve_unknown_alert_returns_failure(alerts):
    assert resolve_sos(alerts, "X") == (False, "Alert not found")


def test_resolve_unknown_alert_does_not_modify(alerts):
    snapshot = {k: dict(v) for k, v in alerts.items()}
    resolve_sos(alerts, "X", "note")
    assert alerts == snapshot


def test_resolve_empty_alerts():
    assert resolve_sos({}, "A1") == (False, "Alert not found")


def test_resolve_none_alerts_raises_type_error():
    with pytest.raises(TypeError):
        resolve_sos(None, "A1")


def test_resolve_unhashable_id_raises_type_error(alerts):
    with pytest.raises(TypeError):
        resolve_sos(alerts, ["A1"])
