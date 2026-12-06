from patient import search_by_name
import json
import pytest


def test_search_by_name_01_normal_example():
    result = search_by_name(patients={'PAT001': {'name': 'Alice'}}, name='Alice')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"PAT001": {"name": "Alice"}}'

def test_search_by_name_02_empty_patients():
    result = search_by_name(patients={}, name='Alice')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_by_name_03_none_input_patients():
    with pytest.raises(AttributeError):
        search_by_name(patients=None, name='Alice')

def test_search_by_name_04_unmatched_key_patients():
    with pytest.raises(TypeError):
        search_by_name(patients={'__edge__': 1}, name='Alice')



def test_search_by_name_07_none_input_name():
    with pytest.raises(AttributeError):
        search_by_name(patients={'PAT001': {'name': 'Alice'}}, name=None)



