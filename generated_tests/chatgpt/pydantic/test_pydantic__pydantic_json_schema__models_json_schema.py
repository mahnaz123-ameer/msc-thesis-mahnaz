from pydantic.json_schema import models_json_schema
import pytest


def test_models_json_schema_01_baseline_example():
    result = models_json_schema(models=[])
    assert type(result).__name__ == 'tuple'

def test_models_json_schema_02_list_of_numbers_models():
    with pytest.raises(TypeError):
        models_json_schema(models=[1, 2, 3])

def test_models_json_schema_03_list_of_texts_models():
    with pytest.raises(ValueError):
        models_json_schema(models=['a', 'b'])

def test_models_json_schema_04_collection_edge_models():
    with pytest.raises(TypeError):
        models_json_schema(models=None)

def test_models_json_schema_05_collection_edge_models():
    with pytest.raises(TypeError):
        models_json_schema(models=[1])

def test_models_json_schema_06_collection_edge_models():
    with pytest.raises(TypeError):
        models_json_schema(models=[2])

def test_models_json_schema_07_collection_edge_models():
    with pytest.raises(TypeError):
        models_json_schema(models=[1, 2])

def test_models_json_schema_08_collection_edge_models():
    with pytest.raises(TypeError):
        models_json_schema(models=[1, 1])

def test_models_json_schema_09_collection_edge_models():
    with pytest.raises(ValueError):
        models_json_schema(models=['x'])

def test_models_json_schema_10_collection_edge_models():
    with pytest.raises(TypeError):
        models_json_schema(models=[None])

def test_models_json_schema_11_collection_edge_models():
    with pytest.raises(TypeError):
        models_json_schema(models=[0, 1, 2])

def test_models_json_schema_12_default_by_alias():
    result = models_json_schema(models=[], by_alias=None)
    assert type(result).__name__ == 'tuple'

def test_models_json_schema_13_no_by_alias():
    result = models_json_schema(models=[], by_alias=False)
    assert type(result).__name__ == 'tuple'

def test_models_json_schema_14_boolean_edge_by_alias():
    result = models_json_schema(models=[], by_alias='true')
    assert type(result).__name__ == 'tuple'

def test_models_json_schema_15_boolean_edge_by_alias():
    result = models_json_schema(models=[], by_alias='false')
    assert type(result).__name__ == 'tuple'

def test_models_json_schema_16_example_title():
    result = models_json_schema(models=[], title='Sample title')
    assert type(result).__name__ == 'tuple'

def test_models_json_schema_17_default_title():
    result = models_json_schema(models=[], title=None)
    assert type(result).__name__ == 'tuple'

def test_models_json_schema_18_string_edge_title():
    result = models_json_schema(models=[], title='')
    assert type(result).__name__ == 'tuple'

def test_models_json_schema_19_string_edge_title():
    result = models_json_schema(models=[], title='x')
    assert type(result).__name__ == 'tuple'

def test_models_json_schema_20_string_edge_title():
    result = models_json_schema(models=[], title='test')
    assert type(result).__name__ == 'tuple'
