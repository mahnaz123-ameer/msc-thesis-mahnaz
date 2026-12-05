from fastapi.dependencies.utils import request_params_to_args
import pytest


def test_request_params_to_args_01_baseline_example():
    result = request_params_to_args(fields=[], received_params={})
    assert type(result).__name__ == 'tuple'

def test_request_params_to_args_02_list_of_numbers_fields():
    with pytest.raises(AttributeError):
        request_params_to_args(fields=[1, 2, 3], received_params={})

def test_request_params_to_args_03_list_of_texts_fields():
    with pytest.raises(AttributeError):
        request_params_to_args(fields=['a', 'b'], received_params={})

def test_request_params_to_args_04_collection_edge_fields():
    result = request_params_to_args(fields=None, received_params={})
    assert type(result).__name__ == 'tuple'

def test_request_params_to_args_05_collection_edge_fields():
    with pytest.raises(AttributeError):
        request_params_to_args(fields=[1], received_params={})

def test_request_params_to_args_06_collection_edge_fields():
    with pytest.raises(AttributeError):
        request_params_to_args(fields=[2], received_params={})

def test_request_params_to_args_07_collection_edge_fields():
    with pytest.raises(AttributeError):
        request_params_to_args(fields=[1, 2], received_params={})

def test_request_params_to_args_08_collection_edge_fields():
    with pytest.raises(AttributeError):
        request_params_to_args(fields=[1, 1], received_params={})

def test_request_params_to_args_09_collection_edge_fields():
    with pytest.raises(AttributeError):
        request_params_to_args(fields=['x'], received_params={})

def test_request_params_to_args_10_collection_edge_fields():
    with pytest.raises(AttributeError):
        request_params_to_args(fields=[None], received_params={})

def test_request_params_to_args_11_collection_edge_fields():
    with pytest.raises(AttributeError):
        request_params_to_args(fields=[0, 1, 2], received_params={})

def test_request_params_to_args_12_received_params():
    result = request_params_to_args(fields=[], received_params={'key': 'value'})
    assert type(result).__name__ == 'tuple'

def test_request_params_to_args_13_mapping_edge_received_params():
    result = request_params_to_args(fields=[], received_params=None)
    assert type(result).__name__ == 'tuple'

def test_request_params_to_args_14_mapping_edge_received_params():
    result = request_params_to_args(fields=[], received_params={'x': 1})
    assert type(result).__name__ == 'tuple'

def test_request_params_to_args_15_mapping_edge_received_params():
    result = request_params_to_args(fields=[], received_params={'items': []})
    assert type(result).__name__ == 'tuple'

def test_request_params_to_args_16_mapping_edge_received_params():
    result = request_params_to_args(fields=[], received_params={'items': {}})
    assert type(result).__name__ == 'tuple'

def test_request_params_to_args_17_mapping_edge_received_params():
    result = request_params_to_args(fields=[], received_params={'data': 1})
    assert type(result).__name__ == 'tuple'

def test_request_params_to_args_18_mapping_edge_received_params():
    result = request_params_to_args(fields=[], received_params={'a': {'b': 1}})
    assert type(result).__name__ == 'tuple'

def test_request_params_to_args_19_mapping_edge_received_params():
    result = request_params_to_args(fields=[], received_params={'x': None})
    assert type(result).__name__ == 'tuple'

def test_request_params_to_args_20_combined_boundary_values():
    with pytest.raises(AttributeError):
        request_params_to_args(fields=[1, 2, 3], received_params=None)
