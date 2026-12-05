import pytest
from fraud import generate_fraud_alert


def test_high_severity_alert():
    alert = generate_fraud_alert("A1", 85, "Location mismatch")
    assert alert == {
        "account_id": "A1",
        "risk_score": 85,
        "severity": "HIGH",
        "reason": "Location mismatch",
        "action_required": True,
    }


def test_medium_severity_alert():
    alert = generate_fraud_alert("A2", 55, "Velocity")
    assert alert["severity"] == "MEDIUM"
    assert alert["action_required"] is False


def test_low_severity_alert():
    alert = generate_fraud_alert("A3", 10, "Odd hour")
    assert alert["severity"] == "LOW"
    assert alert["action_required"] is False


@pytest.mark.parametrize("score, severity, action", [
    (0, "LOW", False),
    (39, "LOW", False),
    (39.99, "LOW", False),
    (40, "MEDIUM", False),
    (69, "MEDIUM", False),
    (69.99, "MEDIUM", False),
    (70, "HIGH", True),
    (100, "HIGH", True),
])
def test_severity_boundaries(score, severity, action):
    alert = generate_fraud_alert("A", score, "r")
    assert alert["severity"] == severity
    assert alert["action_required"] is action
    assert alert["risk_score"] == score


def test_reason_and_account_passed_through():
    alert = generate_fraud_alert(12345, 50, "")
    assert alert["account_id"] == 12345
    assert alert["reason"] == ""


def test_negative_score_returns_none():
    assert generate_fraud_alert("A", -1, "r") is None


def test_score_above_100_returns_none():
    assert generate_fraud_alert("A", 101, "r") is None


def test_none_score_raises():
    with pytest.raises(TypeError):
        generate_fraud_alert("A", None, "r")


def test_string_score_raises():
    with pytest.raises(TypeError):
        generate_fraud_alert("A", "80", "r")
