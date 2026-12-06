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



def test_add_book_06_none_input_book_id():
    result = add_book(catalog={}, book_id=None, title='Sample title', author='sample', isbn='sample')
    assert type(result).__name__ == 'tuple'




def test_add_book_10_none_input_title():
    result = add_book(catalog={}, book_id='BOO001', title=None, author='sample', isbn='sample')
    assert type(result).__name__ == 'tuple'
