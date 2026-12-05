from library import return_book
import json
import pytest


def test_return_book_01_normal_example():
    result = return_book(catalog={'BOO001': {'borrowed': 10}}, borrowed={'STU001': [{'book_id': 'BOO001'}]}, book_id='BOO001', student_id='STU001')
    assert type(result).__name__ == 'tuple'

def test_return_book_02_empty_catalog():
    result = return_book(catalog={}, borrowed={'STU001': [{'book_id': 'BOO001'}]}, book_id='BOO001', student_id='STU001')
    assert type(result).__name__ == 'tuple'

def test_return_book_03_none_input_catalog():
    with pytest.raises(TypeError):
        return_book(catalog=None, borrowed={'STU001': [{'book_id': 'BOO001'}]}, book_id='BOO001', student_id='STU001')

def test_return_book_04_unmatched_key_catalog():
    result = return_book(catalog={'__edge__': 1}, borrowed={'STU001': [{'book_id': 'BOO001'}]}, book_id='BOO001', student_id='STU001')
    assert type(result).__name__ == 'tuple'

def test_return_book_05_empty_borrowed():
    result = return_book(catalog={'BOO001': {'borrowed': 10}}, borrowed={}, book_id='BOO001', student_id='STU001')
    assert type(result).__name__ == 'tuple'

def test_return_book_06_none_input_borrowed():
    with pytest.raises(TypeError):
        return_book(catalog={'BOO001': {'borrowed': 10}}, borrowed=None, book_id='BOO001', student_id='STU001')

def test_return_book_07_unmatched_key_borrowed():
    result = return_book(catalog={'BOO001': {'borrowed': 10}}, borrowed={'__edge__': 1}, book_id='BOO001', student_id='STU001')
    assert type(result).__name__ == 'tuple'

def test_return_book_08_empty_string_book_id():
    result = return_book(catalog={'BOO001': {'borrowed': 10}}, borrowed={'STU001': [{'book_id': 'BOO001'}]}, book_id='', student_id='STU001')
    assert type(result).__name__ == 'tuple'

def test_return_book_09_missing_value_book_id():
    result = return_book(catalog={'BOO001': {'borrowed': 10}}, borrowed={'STU001': [{'book_id': 'BOO001'}]}, book_id='__missing__', student_id='STU001')
    assert type(result).__name__ == 'tuple'

def test_return_book_10_none_input_book_id():
    result = return_book(catalog={'BOO001': {'borrowed': 10}}, borrowed={'STU001': [{'book_id': 'BOO001'}]}, book_id=None, student_id='STU001')
    assert type(result).__name__ == 'tuple'
