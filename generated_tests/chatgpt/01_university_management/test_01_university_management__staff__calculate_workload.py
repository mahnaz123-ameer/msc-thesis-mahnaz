from staff import calculate_workload
import json
import pytest


def test_calculate_workload_01_normal_example():
    result = calculate_workload(courses_assigned=[], credit_hours_per_course={'CHPCI001': 10})
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_workload_02_list_of_numbers_courses_assigned():
    result = calculate_workload(courses_assigned=[1, 2, 3], credit_hours_per_course={'CHPCI001': 10})
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_workload_03_list_of_texts_courses_assigned():
    result = calculate_workload(courses_assigned=['a', 'b'], credit_hours_per_course={'CHPCI001': 10})
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_workload_04_none_input_courses_assigned():
    result = calculate_workload(courses_assigned=None, credit_hours_per_course={'CHPCI001': 10})
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_workload_05_single_element_courses_assigned():
    result = calculate_workload(courses_assigned=[1], credit_hours_per_course={'CHPCI001': 10})
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_workload_06_duplicate_elements_courses_assigned():
    result = calculate_workload(courses_assigned=[1, 1], credit_hours_per_course={'CHPCI001': 10})
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_workload_07_empty_credit_hours_per_course():
    result = calculate_workload(courses_assigned=[], credit_hours_per_course={})
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_workload_08_none_input_credit_hours_per_course():
    result = calculate_workload(courses_assigned=[], credit_hours_per_course=None)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_workload_09_unmatched_key_credit_hours_per_cours():
    result = calculate_workload(courses_assigned=[], credit_hours_per_course={'__edge__': 1})
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_workload_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        calculate_workload(courses_assigned=[1, 2, 3], credit_hours_per_course=None)
