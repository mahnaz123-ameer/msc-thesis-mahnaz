from fastapi.openapi.utils import get_openapi
import pytest


def test_get_openapi_01_baseline_example():
    result = get_openapi(title='Sample title', version='1.0.0', routes=[])
    assert type(result).__name__ == 'dict'


def test_get_openapi_03_string_edge_title():
    with pytest.raises(Exception):
        get_openapi(title=None, version='1.0.0', routes=[])










def test_get_openapi_13_string_edge_version():
    with pytest.raises(Exception):
        get_openapi(title='Sample title', version=None, routes=[])







