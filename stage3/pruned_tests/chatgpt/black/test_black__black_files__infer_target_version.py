from black.files import infer_target_version
import json
import pytest


def test_infer_target_version_01_normal_example():
    result = infer_target_version(pyproject_toml={})
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_infer_target_version_02_pyproject_toml():
    result = infer_target_version(pyproject_toml={'key': 'value'})
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_infer_target_version_03_none_input_pyproject_toml():
    with pytest.raises(AttributeError):
        infer_target_version(pyproject_toml=None)

def test_infer_target_version_04_unmatched_key_pyproject_toml():
    result = infer_target_version(pyproject_toml={'__edge__': 1})
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_infer_target_version_additional_05_alternate_mapping_pyproject_():
    result = infer_target_version(pyproject_toml={'__case_0__': 0})
    assert type(result).__name__ == 'NoneType'





