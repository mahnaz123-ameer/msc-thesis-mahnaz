from library import remove_book
import json
import pytest


def test_remove_book_01_normal_example():
    result = remove_book(catalog={'BOO001': {'borrowed': 0}}, book_id='BOO001')
    assert type(result).__name__ == 'tuple'

def test_remove_book_02_empty_catalog():
    result = remove_book(catalog={}, book_id='BOO001')
    assert type(result).__name__ == 'tuple'

def test_remove_book_03_none_input_catalog():
    with pytest.raises(TypeError):
        remove_book(catalog=None, book_id='BOO001')

def test_remove_book_04_unmatched_key_catalog():
    result = remove_book(catalog={'__edge__': 1}, book_id='BOO001')
    assert type(result).__name__ == 'tuple'

def test_remove_book_05_empty_string_book_id():
    result = remove_book(catalog={'BOO001': {'borrowed': 0}}, book_id='')
    assert type(result).__name__ == 'tuple'

def test_remove_book_06_missing_value_book_id():
    result = remove_book(catalog={'BOO001': {'borrowed': 0}}, book_id='__missing__')
    assert type(result).__name__ == 'tuple'

def test_remove_book_07_none_input_book_id():
    result = remove_book(catalog={'BOO001': {'borrowed': 0}}, book_id=None)
    assert type(result).__name__ == 'tuple'

def test_remove_book_08_alternate_value_book_id():
    result = remove_book(catalog={'BOO001': {'borrowed': 0}}, book_id='BOO001_edge')
    assert type(result).__name__ == 'tuple'

def test_remove_book_09_combined_boundary_inputs():
    result = remove_book(catalog={}, book_id='__missing__')
    assert type(result).__name__ == 'tuple'

def test_remove_book_10_combined_boundary_inputs():
    with pytest.raises(TypeError):
        remove_book(catalog=None, book_id='BOO001_edge')
