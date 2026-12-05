from grades import get_grade_distribution
import json
import pytest


def test_get_grade_distribution_01_normal_example():
    result = get_grade_distribution(marks_list=[10, 20, 10])
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"A+": 0, "A": 0, "A-": 0, "B+": 0, "B": 0, "B-": 0, "C+": 0, "C": 0, "D": 0, "F": 3}'

def test_get_grade_distribution_02_empty_marks_list():
    result = get_grade_distribution(marks_list=[])
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"A+": 0, "A": 0, "A-": 0, "B+": 0, "B": 0, "B-": 0, "C+": 0, "C": 0, "D": 0, "F": 0}'

def test_get_grade_distribution_03_none_input_marks_list():
    with pytest.raises(TypeError):
        get_grade_distribution(marks_list=None)

def test_get_grade_distribution_04_single_element_marks_list():
    result = get_grade_distribution(marks_list=[1])
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"A+": 0, "A": 0, "A-": 0, "B+": 0, "B": 0, "B-": 0, "C+": 0, "C": 0, "D": 0, "F": 1}'

def test_get_grade_distribution_05_duplicate_elements_marks_list():
    result = get_grade_distribution(marks_list=[1, 1])
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"A+": 0, "A": 0, "A-": 0, "B+": 0, "B": 0, "B-": 0, "C+": 0, "C": 0, "D": 0, "F": 2}'

def test_get_grade_distribution_additional_06_edge_collection_marks_list():
    result = get_grade_distribution(marks_list=[2])
    assert type(result).__name__ == 'dict'

def test_get_grade_distribution_additional_07_edge_collection_marks_list():
    with pytest.raises(TypeError):
        get_grade_distribution(marks_list=['x'])

def test_get_grade_distribution_additional_08_edge_collection_marks_list():
    with pytest.raises(TypeError):
        get_grade_distribution(marks_list=['x', 'y'])

def test_get_grade_distribution_additional_09_edge_collection_marks_list():
    result = get_grade_distribution(marks_list=[0])
    assert type(result).__name__ == 'dict'

def test_get_grade_distribution_additional_10_edge_collection_marks_list():
    with pytest.raises(TypeError):
        get_grade_distribution(marks_list=['missing'])
