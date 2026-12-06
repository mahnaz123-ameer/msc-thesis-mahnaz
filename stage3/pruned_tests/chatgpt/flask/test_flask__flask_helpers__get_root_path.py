from flask.helpers import get_root_path
import pytest


def test_get_root_path_01_baseline_example():
    result = get_root_path(import_name='hello')
    assert type(result).__name__ == 'str'



def test_get_root_path_04_string_edge_import_name():
    with pytest.raises(AttributeError):
        get_root_path(import_name=None)


def test_get_root_path_06_string_edge_import_name():
    result = get_root_path(import_name='test')
    assert type(result).__name__ == 'str'






