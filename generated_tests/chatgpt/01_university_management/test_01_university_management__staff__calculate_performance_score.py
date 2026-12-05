from staff import calculate_performance_score
import json
import pytest


def test_calculate_performance_score_01_normal_example():
    result = calculate_performance_score(ratings=[4.5, 9.0, 4.5])
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '6.0'

def test_calculate_performance_score_02_empty_ratings():
    result = calculate_performance_score(ratings=[])
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_performance_score_03_none_input_ratings():
    result = calculate_performance_score(ratings=None)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_performance_score_04_single_element_ratings():
    result = calculate_performance_score(ratings=[1])
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.0'

def test_calculate_performance_score_05_duplicate_elements_ratings():
    result = calculate_performance_score(ratings=[1, 1])
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.0'

def test_calculate_performance_score_additional_06_edge_collection_ratings():
    result = calculate_performance_score(ratings=[2])
    assert type(result).__name__ == 'float'

def test_calculate_performance_score_additional_07_edge_collection_ratings():
    with pytest.raises(TypeError):
        calculate_performance_score(ratings=['x'])

def test_calculate_performance_score_additional_08_edge_collection_ratings():
    with pytest.raises(TypeError):
        calculate_performance_score(ratings=['x', 'y'])

def test_calculate_performance_score_additional_09_edge_collection_ratings():
    result = calculate_performance_score(ratings=[0])
    assert type(result).__name__ == 'NoneType'

def test_calculate_performance_score_additional_10_edge_collection_ratings():
    with pytest.raises(TypeError):
        calculate_performance_score(ratings=['missing'])
