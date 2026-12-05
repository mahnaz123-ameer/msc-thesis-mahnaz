from grades import calculate_cgpa
import json
import pytest


def test_calculate_cgpa_01_normal_example():
    result = calculate_cgpa(all_semesters=[[]])
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_cgpa_02_empty_all_semesters():
    result = calculate_cgpa(all_semesters=[])
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_cgpa_03_none_input_all_semesters():
    result = calculate_cgpa(all_semesters=None)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_cgpa_04_single_element_all_semesters():
    with pytest.raises(TypeError):
        calculate_cgpa(all_semesters=[1])

def test_calculate_cgpa_05_duplicate_elements_all_semesters():
    with pytest.raises(TypeError):
        calculate_cgpa(all_semesters=[1, 1])

def test_calculate_cgpa_additional_06_edge_collection_all_semester():
    with pytest.raises(TypeError):
        calculate_cgpa(all_semesters=[2])

def test_calculate_cgpa_additional_07_edge_collection_all_semester():
    with pytest.raises(ValueError):
        calculate_cgpa(all_semesters=['x'])

def test_calculate_cgpa_additional_08_edge_collection_all_semester():
    with pytest.raises(ValueError):
        calculate_cgpa(all_semesters=['x', 'y'])

def test_calculate_cgpa_additional_09_edge_collection_all_semester():
    with pytest.raises(TypeError):
        calculate_cgpa(all_semesters=[0])

def test_calculate_cgpa_additional_10_edge_collection_all_semester():
    with pytest.raises(ValueError):
        calculate_cgpa(all_semesters=['missing'])
