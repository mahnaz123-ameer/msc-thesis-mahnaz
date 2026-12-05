from grades import count_passed_students
import json
import pytest


def test_count_passed_students_01_normal_example():
    result = count_passed_students(marks_list=[10, 20, 10])
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_count_passed_students_02_empty_marks_list():
    result = count_passed_students(marks_list=[])
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_count_passed_students_03_none_input_marks_list():
    with pytest.raises(TypeError):
        count_passed_students(marks_list=None)

def test_count_passed_students_04_single_element_marks_list():
    result = count_passed_students(marks_list=[1])
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_count_passed_students_05_duplicate_elements_marks_list():
    result = count_passed_students(marks_list=[1, 1])
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_count_passed_students_additional_06_edge_collection_marks_list():
    result = count_passed_students(marks_list=[2])
    assert type(result).__name__ == 'int'

def test_count_passed_students_additional_07_edge_collection_marks_list():
    with pytest.raises(TypeError):
        count_passed_students(marks_list=['x'])

def test_count_passed_students_additional_08_edge_collection_marks_list():
    with pytest.raises(TypeError):
        count_passed_students(marks_list=['x', 'y'])

def test_count_passed_students_additional_09_edge_collection_marks_list():
    result = count_passed_students(marks_list=[0])
    assert type(result).__name__ == 'int'

def test_count_passed_students_additional_10_edge_collection_marks_list():
    with pytest.raises(TypeError):
        count_passed_students(marks_list=['missing'])
