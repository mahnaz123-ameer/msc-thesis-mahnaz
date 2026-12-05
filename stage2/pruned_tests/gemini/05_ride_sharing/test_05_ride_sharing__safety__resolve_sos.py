import pytest
from safety import resolve_sos


def test_resolve_sos_normal_case():
    """Test resolving an existing SOS alert successfully."""
    sos_alerts = {
        "alert_1": {
            "resolved": False,
            "status": "active",
            "resolution": ""
        }
    }
    
    success, message = resolve_sos(sos_alerts, "alert_1", "User is safe")
    
    assert success is True
    assert message == "SOS resolved"
    assert sos_alerts["alert_1"]["resolved"] is True
    assert sos_alerts["alert_1"]["status"] == "resolved"
    assert sos_alerts["alert_1"]["resolution"] == "User is safe"


def test_resolve_sos_default_resolution_note():
    """Test resolving an SOS alert using the default empty resolution note."""
    sos_alerts = {
        "alert_2": {
            "resolved": False,
            "status": "active",
            "resolution": ""
        }
    }
    
    success, message = resolve_sos(sos_alerts, "alert_2")
    
    assert success is True
    assert message == "SOS resolved"
    assert sos_alerts["alert_2"]["resolved"] is True
    assert sos_alerts["alert_2"]["status"] == "resolved"
    assert sos_alerts["alert_2"]["resolution"] == ""


def test_resolve_sos_alert_not_found():
    """Test attempting to resolve an alert ID that does not exist."""
    sos_alerts = {
        "alert_1": {
            "resolved": False,
            "status": "active",
            "resolution": ""
        }
    }
    
    success, message = resolve_sos(sos_alerts, "non_existent_alert", "Note")
    
    assert success is False
    assert message == "Alert not found"
    # Ensure dictionary was not modified
    assert sos_alerts["alert_1"]["resolved"] is False


def test_resolve_sos_empty_dictionary():
    """Test resolving an alert when the alerts dictionary is empty."""
    sos_alerts = {}
    
    success, message = resolve_sos(sos_alerts, "alert_1", "Note")
    
    assert success is False
    assert message == "Alert not found"
    assert sos_alerts == {}


def test_resolve_sos_already_resolved():
    """Test resolving an alert that has already been resolved."""
    sos_alerts = {
        "alert_1": {
            "resolved": True,
            "status": "resolved",
            "resolution": "Initial note"
        }
    }
    
    success, message = resolve_sos(sos_alerts, "alert_1", "Updated note")
    
    assert success is True
    assert message == "SOS resolved"
    assert sos_alerts["alert_1"]["resolved"] is True
    assert sos_alerts["alert_1"]["status"] == "resolved"
    assert sos_alerts["alert_1"]["resolution"] == "Updated note"
