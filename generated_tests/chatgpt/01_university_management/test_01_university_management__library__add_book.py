from library import add_book
import json
import pytest


def test_add_book_01_normal_example():
    result = add_book(catalog={}, book_id='BOO001', title='Sample title', author='sample', isbn='sample')
    assert type(result).__name__ == 'tuple'

def test_add_book_02_none_input_catalog():
    with pytest.raises(TypeError):
        add_book(catalog=None, book_id='BOO001', title='Sample title', author='sample', isbn='sample')

def test_add_book_03_unmatched_key_catalog():
    result = add_book(catalog={'__edge__': 1}, book_id='BOO001', title='Sample title', author='sample', isbn='sample')
    assert type(result).__name__ == 'tuple'

def test_add_book_04_empty_string_book_id():
    result = add_book(catalog={}, book_id='', title='Sample title', author='sample', isbn='sample')
    assert type(result).__name__ == 'tuple'

def test_add_book_05_missing_value_book_id():
    result = add_book(catalog={}, book_id='__missing__', title='Sample title', author='sample', isbn='sample')
    assert type(result).__name__ == 'tuple'

def test_add_book_06_none_input_book_id():
    result = add_book(catalog={}, book_id=None, title='Sample title', author='sample', isbn='sample')
    assert type(result).__name__ == 'tuple'

def test_add_book_07_alternate_value_book_id():
    result = add_book(catalog={}, book_id='BOO001_edge', title='Sample title', author='sample', isbn='sample')
    assert type(result).__name__ == 'tuple'

def test_add_book_08_empty_string_title():
    result = add_book(catalog={}, book_id='BOO001', title='', author='sample', isbn='sample')
    assert type(result).__name__ == 'tuple'

def test_add_book_09_missing_value_title():
    result = add_book(catalog={}, book_id='BOO001', title='__missing__', author='sample', isbn='sample')
    assert type(result).__name__ == 'tuple'

def test_add_book_10_none_input_title():
    result = add_book(catalog={}, book_id='BOO001', title=None, author='sample', isbn='sample')
    assert type(result).__name__ == 'tuple'
