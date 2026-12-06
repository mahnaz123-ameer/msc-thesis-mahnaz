from pydantic._internal._known_annotated_metadata import check_metadata
import json
import pytest


def test_check_metadata_01_normal_example():
    result = check_metadata(metadata={}, allowed=['hello'], source_type=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_check_metadata_02_metadata():
    with pytest.raises(TypeError):
        check_metadata(metadata={'key': 'value'}, allowed=['hello'], source_type=None)

def test_check_metadata_03_none_input_metadata():
    with pytest.raises(AttributeError):
        check_metadata(metadata=None, allowed=['hello'], source_type=None)

def test_check_metadata_04_unmatched_key_metadata():
    with pytest.raises(TypeError):
        check_metadata(metadata={'__edge__': 1}, allowed=['hello'], source_type=None)

def test_check_metadata_05_empty_list_allowed():
    result = check_metadata(metadata={}, allowed=[], source_type=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_check_metadata_06_list_of_numbers_allowed():
    result = check_metadata(metadata={}, allowed=[1, 2, 3], source_type=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_check_metadata_07_list_of_texts_allowed():
    result = check_metadata(metadata={}, allowed=['a', 'b'], source_type=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_check_metadata_08_none_input_allowed():
    with pytest.raises(TypeError):
        check_metadata(metadata={}, allowed=None, source_type=None)

def test_check_metadata_09_single_element_allowed():
    result = check_metadata(metadata={}, allowed=[1], source_type=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_check_metadata_10_duplicate_elements_allowed():
    result = check_metadata(metadata={}, allowed=[1, 1], source_type=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
