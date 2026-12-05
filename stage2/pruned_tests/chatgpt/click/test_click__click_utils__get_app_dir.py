from click.utils import get_app_dir
import json
import pytest


def test_get_app_dir_01_normal_example():
    result = get_app_dir(app_name='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"/Users/mahnazameer/Library/Application Support/hello"'

def test_get_app_dir_02_app_name():
    result = get_app_dir(app_name='Alice')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"/Users/mahnazameer/Library/Application Support/Alice"'

def test_get_app_dir_03_empty_string_app_name():
    result = get_app_dir(app_name='')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"/Users/mahnazameer/Library/Application Support/"'

def test_get_app_dir_04_missing_value_app_name():
    result = get_app_dir(app_name='__missing__')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"/Users/mahnazameer/Library/Application Support/__missing__"'

def test_get_app_dir_05_none_input_app_name():
    with pytest.raises(TypeError):
        get_app_dir(app_name=None)

def test_get_app_dir_06_alternate_value_app_name():
    result = get_app_dir(app_name='hello_edge')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"/Users/mahnazameer/Library/Application Support/hello_edge"'

def test_get_app_dir_07_no_roaming():
    result = get_app_dir(app_name='hello', roaming=False)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"/Users/mahnazameer/Library/Application Support/hello"'

def test_get_app_dir_08_none_input_roaming():
    result = get_app_dir(app_name='hello', roaming=None)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"/Users/mahnazameer/Library/Application Support/hello"'

def test_get_app_dir_09_yes_force_posix():
    result = get_app_dir(app_name='hello', force_posix=True)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"/Users/mahnazameer/.hello"'

def test_get_app_dir_10_none_input_force_posix():
    result = get_app_dir(app_name='hello', force_posix=None)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"/Users/mahnazameer/Library/Application Support/hello"'
