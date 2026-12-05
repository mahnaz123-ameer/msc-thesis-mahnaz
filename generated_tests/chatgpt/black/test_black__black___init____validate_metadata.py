from black import validate_metadata
import json
import pytest


def test_validate_metadata_01_normal_example():
    result = validate_metadata(nb={})
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_validate_metadata_02_nb():
    result = validate_metadata(nb={'key': 'value'})
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_validate_metadata_03_none_input_nb():
    with pytest.raises(AttributeError):
        validate_metadata(nb=None)

def test_validate_metadata_04_unmatched_key_nb():
    result = validate_metadata(nb={'__edge__': 1})
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_validate_metadata_additional_05_alternate_mapping_nb():
    result = validate_metadata(nb={'__case_0__': 0})
    assert type(result).__name__ == 'NoneType'

def test_validate_metadata_additional_06_alternate_mapping_nb():
    result = validate_metadata(nb={'__case_1__': 1})
    assert type(result).__name__ == 'NoneType'

def test_validate_metadata_additional_07_alternate_mapping_nb():
    result = validate_metadata(nb={'__case_2__': 2})
    assert type(result).__name__ == 'NoneType'

def test_validate_metadata_additional_08_alternate_mapping_nb():
    result = validate_metadata(nb={'__case_3__': 3})
    assert type(result).__name__ == 'NoneType'

def test_validate_metadata_additional_09_alternate_mapping_nb():
    result = validate_metadata(nb={'__case_4__': 4})
    assert type(result).__name__ == 'NoneType'

def test_validate_metadata_additional_10_alternate_mapping_nb():
    result = validate_metadata(nb={'__case_5__': 5})
    assert type(result).__name__ == 'NoneType'
