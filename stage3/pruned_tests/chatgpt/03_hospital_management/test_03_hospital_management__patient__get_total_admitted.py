from patient import get_total_admitted
import json
import pytest


def test_get_total_admitted_01_normal_example():
    result = get_total_admitted(patients={'PAT001': {'admitted': True}})
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1'

def test_get_total_admitted_02_empty_patients():
    result = get_total_admitted(patients={})
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_get_total_admitted_03_none_input_patients():
    with pytest.raises(AttributeError):
        get_total_admitted(patients=None)

def test_get_total_admitted_04_unmatched_key_patients():
    with pytest.raises(TypeError):
        get_total_admitted(patients={'__edge__': 1})






