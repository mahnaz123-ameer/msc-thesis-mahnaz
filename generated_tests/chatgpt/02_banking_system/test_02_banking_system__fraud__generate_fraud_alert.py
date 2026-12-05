from fraud import generate_fraud_alert
import json
import pytest


def test_generate_fraud_alert_01_normal_example():
    result = generate_fraud_alert(account_id='ACC001', risk_score=85, reason='Requested by user')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"account_id": "ACC001", "risk_score": 85, "severity": "HIGH", "reason": "Requested by user", "action_required": true}'

def test_generate_fraud_alert_02_empty_string_account_id():
    result = generate_fraud_alert(account_id='', risk_score=85, reason='Requested by user')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"account_id": "", "risk_score": 85, "severity": "HIGH", "reason": "Requested by user", "action_required": true}'

def test_generate_fraud_alert_03_missing_value_account_id():
    result = generate_fraud_alert(account_id='__missing__', risk_score=85, reason='Requested by user')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"account_id": "__missing__", "risk_score": 85, "severity": "HIGH", "reason": "Requested by user", "action_required": true}'

def test_generate_fraud_alert_04_none_input_account_id():
    result = generate_fraud_alert(account_id=None, risk_score=85, reason='Requested by user')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"account_id": null, "risk_score": 85, "severity": "HIGH", "reason": "Requested by user", "action_required": true}'

def test_generate_fraud_alert_05_alternate_value_account_id():
    result = generate_fraud_alert(account_id='ACC001_edge', risk_score=85, reason='Requested by user')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"account_id": "ACC001_edge", "risk_score": 85, "severity": "HIGH", "reason": "Requested by user", "action_required": true}'

def test_generate_fraud_alert_06_zero_risk_score():
    result = generate_fraud_alert(account_id='ACC001', risk_score=0, reason='Requested by user')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"account_id": "ACC001", "risk_score": 0, "severity": "LOW", "reason": "Requested by user", "action_required": false}'

def test_generate_fraud_alert_07_one_risk_score():
    result = generate_fraud_alert(account_id='ACC001', risk_score=1, reason='Requested by user')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"account_id": "ACC001", "risk_score": 1, "severity": "LOW", "reason": "Requested by user", "action_required": false}'

def test_generate_fraud_alert_08_risk_score():
    result = generate_fraud_alert(account_id='ACC001', risk_score=10, reason='Requested by user')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"account_id": "ACC001", "risk_score": 10, "severity": "LOW", "reason": "Requested by user", "action_required": false}'

def test_generate_fraud_alert_09_risk_score():
    result = generate_fraud_alert(account_id='ACC001', risk_score=100, reason='Requested by user')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"account_id": "ACC001", "risk_score": 100, "severity": "HIGH", "reason": "Requested by user", "action_required": true}'

def test_generate_fraud_alert_10_negative_risk_score():
    result = generate_fraud_alert(account_id='ACC001', risk_score=-1, reason='Requested by user')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
