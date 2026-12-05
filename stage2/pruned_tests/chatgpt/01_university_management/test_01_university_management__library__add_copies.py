from library import add_copies
import json
import pytest


def test_add_copies_01_normal_example():
    result = add_copies(catalog={'BOO001': {'copies': 10}}, book_id='BOO001', additional_copies=10)
    assert type(result).__name__ == 'tuple'

def test_add_copies_02_empty_catalog():
    result = add_copies(catalog={}, book_id='BOO001', additional_copies=10)
    assert type(result).__name__ == 'tuple'

def test_add_copies_03_none_input_catalog():
    with pytest.raises(TypeError):
        add_copies(catalog=None, book_id='BOO001', additional_copies=10)

def test_add_copies_04_unmatched_key_catalog():
    result = add_copies(catalog={'__edge__': 1}, book_id='BOO001', additional_copies=10)
    assert type(result).__name__ == 'tuple'

def test_add_copies_05_empty_string_book_id():
    result = add_copies(catalog={'BOO001': {'copies': 10}}, book_id='', additional_copies=10)
    assert type(result).__name__ == 'tuple'

def test_add_copies_06_missing_value_book_id():
    result = add_copies(catalog={'BOO001': {'copies': 10}}, book_id='__missing__', additional_copies=10)
    assert type(result).__name__ == 'tuple'

def test_add_copies_07_none_input_book_id():
    result = add_copies(catalog={'BOO001': {'copies': 10}}, book_id=None, additional_copies=10)
    assert type(result).__name__ == 'tuple'

def test_add_copies_08_alternate_value_book_id():
    result = add_copies(catalog={'BOO001': {'copies': 10}}, book_id='BOO001_edge', additional_copies=10)
    assert type(result).__name__ == 'tuple'

def test_add_copies_09_zero_additional_copies():
    result = add_copies(catalog={'BOO001': {'copies': 10}}, book_id='BOO001', additional_copies=0)
    assert type(result).__name__ == 'tuple'

def test_add_copies_10_one_additional_copies():
    result = add_copies(catalog={'BOO001': {'copies': 10}}, book_id='BOO001', additional_copies=1)
    assert type(result).__name__ == 'tuple'
