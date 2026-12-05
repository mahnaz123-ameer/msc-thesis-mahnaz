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

def test_infer_target_version_additional_06_alternate_mapping_pyproject_():
    result = infer_target_version(pyproject_toml={'__case_1__': 1})
    assert type(result).__name__ == 'NoneType'

def test_infer_target_version_additional_07_alternate_mapping_pyproject_():
    result = infer_target_version(pyproject_toml={'__case_2__': 2})
    assert type(result).__name__ == 'NoneType'

def test_infer_target_version_additional_08_alternate_mapping_pyproject_():
    result = infer_target_version(pyproject_toml={'__case_3__': 3})
    assert type(result).__name__ == 'NoneType'

def test_infer_target_version_additional_09_alternate_mapping_pyproject_():
    result = infer_target_version(pyproject_toml={'__case_4__': 4})
    assert type(result).__name__ == 'NoneType'

def test_infer_target_version_additional_10_alternate_mapping_pyproject_():
    result = infer_target_version(pyproject_toml={'__case_5__': 5})
    assert type(result).__name__ == 'NoneType'
