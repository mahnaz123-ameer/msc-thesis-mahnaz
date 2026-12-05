from staff import add_staff
import json
import pytest


def test_add_staff_01_normal_example():
    result = add_staff(staff={}, staff_id='STA001', name='Alice', role='student', basic_salary=50000, department='CSE')
    assert type(result).__name__ == 'tuple'

def test_add_staff_02_none_input_staff():
    with pytest.raises(TypeError):
        add_staff(staff=None, staff_id='STA001', name='Alice', role='student', basic_salary=50000, department='CSE')

def test_add_staff_03_unmatched_key_staff():
    result = add_staff(staff={'__edge__': 1}, staff_id='STA001', name='Alice', role='student', basic_salary=50000, department='CSE')
    assert type(result).__name__ == 'tuple'

def test_add_staff_04_empty_string_staff_id():
    result = add_staff(staff={}, staff_id='', name='Alice', role='student', basic_salary=50000, department='CSE')
    assert type(result).__name__ == 'tuple'

def test_add_staff_05_missing_value_staff_id():
    result = add_staff(staff={}, staff_id='__missing__', name='Alice', role='student', basic_salary=50000, department='CSE')
    assert type(result).__name__ == 'tuple'

def test_add_staff_06_none_input_staff_id():
    result = add_staff(staff={}, staff_id=None, name='Alice', role='student', basic_salary=50000, department='CSE')
    assert type(result).__name__ == 'tuple'

def test_add_staff_07_alternate_value_staff_id():
    result = add_staff(staff={}, staff_id='STA001_edge', name='Alice', role='student', basic_salary=50000, department='CSE')
    assert type(result).__name__ == 'tuple'

def test_add_staff_08_empty_string_name():
    result = add_staff(staff={}, staff_id='STA001', name='', role='student', basic_salary=50000, department='CSE')
    assert type(result).__name__ == 'tuple'

def test_add_staff_09_missing_value_name():
    result = add_staff(staff={}, staff_id='STA001', name='__missing__', role='student', basic_salary=50000, department='CSE')
    assert type(result).__name__ == 'tuple'

def test_add_staff_10_none_input_name():
    result = add_staff(staff={}, staff_id='STA001', name=None, role='student', basic_salary=50000, department='CSE')
    assert type(result).__name__ == 'tuple'
