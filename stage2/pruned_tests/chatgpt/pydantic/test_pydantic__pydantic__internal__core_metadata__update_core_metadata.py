from pydantic._internal._core_metadata import update_core_metadata
import pytest


def test_update_core_metadata_01_baseline_example():
    result = update_core_metadata(None)
    assert type(result).__name__ == 'NoneType'

def test_update_core_metadata_02_any_type_edge_core_metadata():
    result = update_core_metadata('')
    assert type(result).__name__ == 'NoneType'

def test_update_core_metadata_03_any_type_edge_core_metadata():
    result = update_core_metadata(0)
    assert type(result).__name__ == 'NoneType'

def test_update_core_metadata_04_any_type_edge_core_metadata():
    result = update_core_metadata(1)
    assert type(result).__name__ == 'NoneType'

def test_update_core_metadata_05_any_type_edge_core_metadata():
    result = update_core_metadata(-1)
    assert type(result).__name__ == 'NoneType'

def test_update_core_metadata_06_any_type_edge_core_metadata():
    result = update_core_metadata(0.5)
    assert type(result).__name__ == 'NoneType'

def test_update_core_metadata_07_any_type_edge_core_metadata():
    result = update_core_metadata('x')
    assert type(result).__name__ == 'NoneType'

def test_update_core_metadata_08_any_type_edge_core_metadata():
    result = update_core_metadata('1')
    assert type(result).__name__ == 'NoneType'

def test_update_core_metadata_09_any_type_edge_core_metadata():
    result = update_core_metadata([])
    assert type(result).__name__ == 'NoneType'

def test_update_core_metadata_10_any_type_edge_core_metadata():
    result = update_core_metadata([1])
    assert type(result).__name__ == 'NoneType'

def test_update_core_metadata_11_any_type_edge_core_metadata():
    result = update_core_metadata([1, 2])
    assert type(result).__name__ == 'NoneType'

def test_update_core_metadata_12_any_type_edge_core_metadata():
    result = update_core_metadata({})
    assert type(result).__name__ == 'NoneType'

def test_update_core_metadata_13_any_type_edge_core_metadata():
    result = update_core_metadata({'x': 1})
    assert type(result).__name__ == 'NoneType'

def test_update_core_metadata_14_any_type_edge_core_metadata():
    result = update_core_metadata({'items': []})
    assert type(result).__name__ == 'NoneType'

def test_update_core_metadata_15_default_pydantic_js_functions():
    result = update_core_metadata(None, pydantic_js_functions=None)
    assert type(result).__name__ == 'NoneType'

def test_update_core_metadata_16_list_of_numbers_pydantic_js_fu():
    with pytest.raises(AttributeError):
        update_core_metadata(None, pydantic_js_functions=[1, 2, 3])

def test_update_core_metadata_17_list_of_texts_pydantic_js_func():
    with pytest.raises(AttributeError):
        update_core_metadata(None, pydantic_js_functions=['a', 'b'])

def test_update_core_metadata_18_collection_edge_pydantic_js_fu():
    with pytest.raises(AttributeError):
        update_core_metadata(None, pydantic_js_functions=[1])

def test_update_core_metadata_19_collection_edge_pydantic_js_fu():
    with pytest.raises(AttributeError):
        update_core_metadata(None, pydantic_js_functions=[2])

def test_update_core_metadata_20_collection_edge_pydantic_js_fu():
    with pytest.raises(AttributeError):
        update_core_metadata(None, pydantic_js_functions=[1, 2])
