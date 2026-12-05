from grades import calculate_weighted_average
import json
import pytest


def test_calculate_weighted_average_01_normal_example():
    result = calculate_weighted_average(assessments=[])
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_weighted_average_02_list_of_numbers_assessments():
    with pytest.raises(TypeError):
        calculate_weighted_average(assessments=[1, 2, 3])

def test_calculate_weighted_average_03_list_of_texts_assessments():
    with pytest.raises(ValueError):
        calculate_weighted_average(assessments=['a', 'b'])

def test_calculate_weighted_average_04_none_input_assessments():
    result = calculate_weighted_average(assessments=None)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_weighted_average_05_single_element_assessments():
    with pytest.raises(TypeError):
        calculate_weighted_average(assessments=[1])

def test_calculate_weighted_average_06_duplicate_elements_assessments():
    with pytest.raises(TypeError):
        calculate_weighted_average(assessments=[1, 1])

def test_calculate_weighted_average_additional_07_edge_collection_assessments():
    with pytest.raises(TypeError):
        calculate_weighted_average(assessments=[2])

def test_calculate_weighted_average_additional_08_edge_collection_assessments():
    with pytest.raises(ValueError):
        calculate_weighted_average(assessments=['x'])

def test_calculate_weighted_average_additional_09_edge_collection_assessments():
    with pytest.raises(ValueError):
        calculate_weighted_average(assessments=['x', 'y'])

def test_calculate_weighted_average_additional_10_edge_collection_assessments():
    with pytest.raises(TypeError):
        calculate_weighted_average(assessments=[0])
