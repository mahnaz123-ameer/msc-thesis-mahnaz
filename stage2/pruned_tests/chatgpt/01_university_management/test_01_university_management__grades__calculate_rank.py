from grades import calculate_rank
import json
import pytest


def test_calculate_rank_01_normal_example():
    result = calculate_rank(marks_list=[], student_marks=85)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_rank_02_list_of_numbers_marks_list():
    result = calculate_rank(marks_list=[1, 2, 3], student_marks=85)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_rank_03_list_of_texts_marks_list():
    result = calculate_rank(marks_list=['a', 'b'], student_marks=85)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_rank_04_none_input_marks_list():
    result = calculate_rank(marks_list=None, student_marks=85)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_rank_05_single_element_marks_list():
    result = calculate_rank(marks_list=[1], student_marks=85)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_rank_06_duplicate_elements_marks_list():
    result = calculate_rank(marks_list=[1, 1], student_marks=85)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_rank_07_zero_student_marks():
    result = calculate_rank(marks_list=[], student_marks=0)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_rank_08_one_student_marks():
    result = calculate_rank(marks_list=[], student_marks=1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_rank_09_student_marks():
    result = calculate_rank(marks_list=[], student_marks=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_rank_10_student_marks():
    result = calculate_rank(marks_list=[], student_marks=100)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
