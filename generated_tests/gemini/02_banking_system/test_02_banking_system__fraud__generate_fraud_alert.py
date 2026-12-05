import pytest
from fraud import generate_fraud_alert


def test_generate_fraud_alert_high_risk():
    result = generate_fraud_alert("acc_123", 85, "Multiple failed login attempts")
    expected = {
        "account_id": "acc_123",
        "risk_score": 85,
        "severity": "HIGH",
        "reason": "Multiple failed login attempts",
        "action_required": True,
    }
    assert result == expected


def test_generate_fraud_alert_medium_risk():
    result = generate_fraud_alert("acc_456", 50, "Unusual transaction location")
    expected = {
        "account_id": "acc_456",
        "risk_score": 50,
        "severity": "MEDIUM",
        "reason": "Unusual transaction location",
        "action_required": False,
    }
    assert result == expected


def test_generate_fraud_alert_low_risk():
    result = generate_fraud_alert("acc_789", 20, "Small test transaction")
    expected = {
        "account_id": "acc_789",
        "risk_score": 20,
        "severity": "LOW",
        "reason": "Small test transaction",
        "action_required": False,
    }
    assert result == expected


def test_generate_fraud_alert_boundary_zero():
    result = generate_fraud_alert("acc_000", 0, "Zero risk")
    expected = {
        "account_id": "acc_000",
        "risk_score": 0,
        "severity": "LOW",
        "reason": "Zero risk",
        "action_required": False,
    }
    assert result == expected


def test_generate_fraud_alert_boundary_forty():
    result = generate_fraud_alert("acc_040", 40, "Borderline medium risk")
    expected = {
        "account_id": "acc_040",
        "risk_score": 40,
        "severity": "MEDIUM",
        "reason": "Borderline medium risk",
        "action_required": False,
    }
    assert result == expected


def test_generate_fraud_alert_boundary_seventy():
    result = generate_fraud_alert("acc_070", 70, "Borderline high risk")
    expected = {
        "account_id": "acc_070",
        "risk_score": 70,
        "severity": "HIGH",
        "reason": "Borderline high risk",
        "action_required": True,
    }
    assert result == expected


def test_generate_fraud_alert_boundary_one_hundred():
    result = generate_fraud_alert("acc_100", 100, "Maximum risk")
    expected = {
        "account_id": "acc_100",
        "risk_score": 100,
        "severity": "HIGH",
        "reason": "Maximum risk",
        "action_required": True,
    }
    assert result == expected


def test_generate_fraud_alert_invalid_risk_score_negative():
    result = generate_fraud_alert("acc_neg", -1, "Invalid negative score")
    assert result is None


def test_generate_fraud_alert_invalid_risk_score_too_high():
    result = generate_fraud_alert("acc_high", 101, "Invalid high score")
    assert result is None
