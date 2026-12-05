from fastapi.routing import iter_route_contexts
import json
import pytest


def test_iter_route_contexts_01_normal_example():
    result = iter_route_contexts(routes=[])
    assert type(result).__name__ == 'generator'

def test_iter_route_contexts_02_list_of_numbers_routes():
    result = iter_route_contexts(routes=[1, 2, 3])
    assert type(result).__name__ == 'generator'

def test_iter_route_contexts_03_list_of_texts_routes():
    result = iter_route_contexts(routes=['a', 'b'])
    assert type(result).__name__ == 'generator'

def test_iter_route_contexts_04_none_input_routes():
    result = iter_route_contexts(routes=None)
    assert type(result).__name__ == 'generator'

def test_iter_route_contexts_05_single_element_routes():
    result = iter_route_contexts(routes=[1])
    assert type(result).__name__ == 'generator'

def test_iter_route_contexts_06_duplicate_elements_routes():
    result = iter_route_contexts(routes=[1, 1])
    assert type(result).__name__ == 'generator'

def test_iter_route_contexts_additional_07_edge_collection_routes():
    result = iter_route_contexts(routes=[2])
    assert type(result).__name__ == 'generator'

def test_iter_route_contexts_additional_08_edge_collection_routes():
    result = iter_route_contexts(routes=['x'])
    assert type(result).__name__ == 'generator'

def test_iter_route_contexts_additional_09_edge_collection_routes():
    result = iter_route_contexts(routes=['x', 'y'])
    assert type(result).__name__ == 'generator'

def test_iter_route_contexts_additional_10_edge_collection_routes():
    result = iter_route_contexts(routes=[0])
    assert type(result).__name__ == 'generator'
