from grades import calculate_sgpa
import json
import pytest


def test_calculate_sgpa_01_normal_example():
    result = calculate_sgpa(courses=[])
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_sgpa_02_list_of_numbers_courses():
    with pytest.raises(TypeError):
        calculate_sgpa(courses=[1, 2, 3])

def test_calculate_sgpa_03_list_of_texts_courses():
    with pytest.raises(ValueError):
        calculate_sgpa(courses=['a', 'b'])

def test_calculate_sgpa_04_none_input_courses():
    result = calculate_sgpa(courses=None)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_sgpa_05_single_element_courses():
    with pytest.raises(TypeError):
        calculate_sgpa(courses=[1])

def test_calculate_sgpa_06_duplicate_elements_courses():
    with pytest.raises(TypeError):
        calculate_sgpa(courses=[1, 1])

def test_calculate_sgpa_additional_07_edge_collection_courses():
    with pytest.raises(TypeError):
        calculate_sgpa(courses=[2])

def test_calculate_sgpa_additional_08_edge_collection_courses():
    with pytest.raises(ValueError):
        calculate_sgpa(courses=['x'])

def test_calculate_sgpa_additional_09_edge_collection_courses():
    with pytest.raises(ValueError):
        calculate_sgpa(courses=['x', 'y'])

def test_calculate_sgpa_additional_10_edge_collection_courses():
    with pytest.raises(TypeError):
        calculate_sgpa(courses=[0])
