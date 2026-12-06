from safety import get_active_sos_alerts
import json
import pytest


def test_get_active_sos_alerts_01_normal_example():
    result = get_active_sos_alerts(sos_alerts={'SA001': {'resolved': True}})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_active_sos_alerts_02_empty_sos_alerts():
    result = get_active_sos_alerts(sos_alerts={})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_active_sos_alerts_03_none_input_sos_alerts():
    with pytest.raises(AttributeError):
        get_active_sos_alerts(sos_alerts=None)

def test_get_active_sos_alerts_04_unmatched_key_sos_alerts():
    with pytest.raises(TypeError):
        get_active_sos_alerts(sos_alerts={'__edge__': 1})






