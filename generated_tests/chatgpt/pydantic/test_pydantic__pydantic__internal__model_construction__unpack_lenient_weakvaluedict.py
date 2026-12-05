from pydantic._internal._model_construction import unpack_lenient_weakvaluedict
import json
import pytest


def test_unpack_lenient_weakvaluedict_01_normal_example():
    result = unpack_lenient_weakvaluedict(d={})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_unpack_lenient_weakvaluedict_02_nothing_none_d():
    result = unpack_lenient_weakvaluedict(d=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_unpack_lenient_weakvaluedict_03_d():
    result = unpack_lenient_weakvaluedict(d={'key': 'value'})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"key": "value"}'

def test_unpack_lenient_weakvaluedict_04_unmatched_key_d():
    result = unpack_lenient_weakvaluedict(d={'__edge__': 1})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"__edge__": 1}'

def test_unpack_lenient_weakvaluedict_additional_05_alternate_mapping_d():
    result = unpack_lenient_weakvaluedict(d={'__case_0__': 0})
    assert type(result).__name__ == 'dict'

def test_unpack_lenient_weakvaluedict_additional_06_alternate_mapping_d():
    result = unpack_lenient_weakvaluedict(d={'__case_1__': 1})
    assert type(result).__name__ == 'dict'

def test_unpack_lenient_weakvaluedict_additional_07_alternate_mapping_d():
    result = unpack_lenient_weakvaluedict(d={'__case_2__': 2})
    assert type(result).__name__ == 'dict'

def test_unpack_lenient_weakvaluedict_additional_08_alternate_mapping_d():
    result = unpack_lenient_weakvaluedict(d={'__case_3__': 3})
    assert type(result).__name__ == 'dict'

def test_unpack_lenient_weakvaluedict_additional_09_alternate_mapping_d():
    result = unpack_lenient_weakvaluedict(d={'__case_4__': 4})
    assert type(result).__name__ == 'dict'

def test_unpack_lenient_weakvaluedict_additional_10_alternate_mapping_d():
    result = unpack_lenient_weakvaluedict(d={'__case_5__': 5})
    assert type(result).__name__ == 'dict'
