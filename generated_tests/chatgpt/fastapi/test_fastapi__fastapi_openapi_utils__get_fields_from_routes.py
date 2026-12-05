from fastapi.openapi.utils import get_fields_from_routes
import pytest


def test_get_fields_from_routes_01_baseline_example():
    result = get_fields_from_routes(routes=[])
    assert type(result).__name__ == 'list'

def test_get_fields_from_routes_02_list_of_numbers_routes():
    result = get_fields_from_routes(routes=[1, 2, 3])
    assert type(result).__name__ == 'list'

def test_get_fields_from_routes_03_list_of_texts_routes():
    result = get_fields_from_routes(routes=['a', 'b'])
    assert type(result).__name__ == 'list'

def test_get_fields_from_routes_04_collection_edge_routes():
    with pytest.raises(TypeError):
        get_fields_from_routes(routes=None)

def test_get_fields_from_routes_05_collection_edge_routes():
    result = get_fields_from_routes(routes=[1])
    assert type(result).__name__ == 'list'

def test_get_fields_from_routes_06_collection_edge_routes():
    result = get_fields_from_routes(routes=[2])
    assert type(result).__name__ == 'list'

def test_get_fields_from_routes_07_collection_edge_routes():
    result = get_fields_from_routes(routes=[1, 2])
    assert type(result).__name__ == 'list'

def test_get_fields_from_routes_08_collection_edge_routes():
    result = get_fields_from_routes(routes=[1, 1])
    assert type(result).__name__ == 'list'

def test_get_fields_from_routes_09_collection_edge_routes():
    result = get_fields_from_routes(routes=['x'])
    assert type(result).__name__ == 'list'

def test_get_fields_from_routes_10_collection_edge_routes():
    result = get_fields_from_routes(routes=[None])
    assert type(result).__name__ == 'list'

def test_get_fields_from_routes_11_collection_edge_routes():
    result = get_fields_from_routes(routes=[0, 1, 2])
    assert type(result).__name__ == 'list'
