from fastapi.openapi.utils import get_openapi
import pytest


def test_get_openapi_01_baseline_example():
    result = get_openapi(title='Sample title', version='1.0.0', routes=[])
    assert type(result).__name__ == 'dict'

def test_get_openapi_02_string_edge_title():
    result = get_openapi(title='', version='1.0.0', routes=[])
    assert type(result).__name__ == 'dict'

def test_get_openapi_03_string_edge_title():
    with pytest.raises(Exception):
        get_openapi(title=None, version='1.0.0', routes=[])

def test_get_openapi_04_string_edge_title():
    result = get_openapi(title='x', version='1.0.0', routes=[])
    assert type(result).__name__ == 'dict'

def test_get_openapi_05_string_edge_title():
    result = get_openapi(title='test', version='1.0.0', routes=[])
    assert type(result).__name__ == 'dict'

def test_get_openapi_06_string_edge_title():
    result = get_openapi(title='__missing__', version='1.0.0', routes=[])
    assert type(result).__name__ == 'dict'

def test_get_openapi_07_string_edge_title():
    result = get_openapi(title='/', version='1.0.0', routes=[])
    assert type(result).__name__ == 'dict'

def test_get_openapi_08_string_edge_title():
    result = get_openapi(title='0', version='1.0.0', routes=[])
    assert type(result).__name__ == 'dict'

def test_get_openapi_09_string_edge_title():
    result = get_openapi(title='https://example.com', version='1.0.0', routes=[])
    assert type(result).__name__ == 'dict'

def test_get_openapi_10_string_edge_title():
    result = get_openapi(title='aaaaaaaaaaaaaaaaaaaa', version='1.0.0', routes=[])
    assert type(result).__name__ == 'dict'

def test_get_openapi_11_string_edge_title():
    result = get_openapi(title='invalid', version='1.0.0', routes=[])
    assert type(result).__name__ == 'dict'

def test_get_openapi_12_string_edge_version():
    result = get_openapi(title='Sample title', version='', routes=[])
    assert type(result).__name__ == 'dict'

def test_get_openapi_13_string_edge_version():
    with pytest.raises(Exception):
        get_openapi(title='Sample title', version=None, routes=[])

def test_get_openapi_14_string_edge_version():
    result = get_openapi(title='Sample title', version='x', routes=[])
    assert type(result).__name__ == 'dict'

def test_get_openapi_15_string_edge_version():
    result = get_openapi(title='Sample title', version='test', routes=[])
    assert type(result).__name__ == 'dict'

def test_get_openapi_16_string_edge_version():
    result = get_openapi(title='Sample title', version='__missing__', routes=[])
    assert type(result).__name__ == 'dict'

def test_get_openapi_17_string_edge_version():
    result = get_openapi(title='Sample title', version='/', routes=[])
    assert type(result).__name__ == 'dict'

def test_get_openapi_18_string_edge_version():
    result = get_openapi(title='Sample title', version='0', routes=[])
    assert type(result).__name__ == 'dict'

def test_get_openapi_19_string_edge_version():
    result = get_openapi(title='Sample title', version='https://example.com', routes=[])
    assert type(result).__name__ == 'dict'

def test_get_openapi_20_string_edge_version():
    result = get_openapi(title='Sample title', version='aaaaaaaaaaaaaaaaaaaa', routes=[])
    assert type(result).__name__ == 'dict'
