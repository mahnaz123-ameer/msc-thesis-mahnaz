from httpx._urlparse import normalize_path
import pytest


def test_normalize_path_01_baseline_example():
    result = normalize_path(path='/items/1')
    assert type(result).__name__ == 'str'


def test_normalize_path_03_example_path():
    result = normalize_path(path='/tmp/example.txt')
    assert type(result).__name__ == 'str'


def test_normalize_path_05_string_edge_path():
    with pytest.raises(TypeError):
        normalize_path(path=None)







