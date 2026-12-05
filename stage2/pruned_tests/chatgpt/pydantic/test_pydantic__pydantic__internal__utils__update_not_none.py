from pydantic._internal._utils import update_not_none
import json
import pytest


def test_update_not_none_01_normal_example():
    result = update_not_none(mapping={})
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_update_not_none_02_mapping():
    result = update_not_none(mapping={'key': 'value'})
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_update_not_none_03_none_input_mapping():
    with pytest.raises(AttributeError):
        update_not_none(mapping=None)

def test_update_not_none_04_unmatched_key_mapping():
    result = update_not_none(mapping={'__edge__': 1})
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_update_not_none_05_unmatched_key_update():
    result = update_not_none(mapping={}, __edge__=1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_update_not_none_06_combined_boundary_inputs():
    result = update_not_none(mapping={'key': 'value'}, __edge__=1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_update_not_none_07_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        update_not_none(mapping=None, __edge__=1)

def test_update_not_none_08_combined_boundary_inputs():
    result = update_not_none(mapping={'__edge__': 1}, __edge__=1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_update_not_none_additional_09_alternate_mapping_mapping():
    result = update_not_none(mapping={'__case_0__': 0})
    assert type(result).__name__ == 'NoneType'

def test_update_not_none_additional_10_alternate_mapping_mapping():
    result = update_not_none(mapping={'__case_1__': 1})
    assert type(result).__name__ == 'NoneType'
