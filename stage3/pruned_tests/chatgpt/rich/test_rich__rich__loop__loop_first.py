from rich._loop import loop_first
import json
import pytest


def test_loop_first_01_normal_example():
    result = loop_first(values=['apples', 'oranges', 'pears', 'lemons'])
    assert type(result).__name__ == 'generator'

def test_loop_first_02_from_the_library_s_tests_values():
    result = loop_first(values=[])
    assert type(result).__name__ == 'generator'

def test_loop_first_03_list_of_numbers_values():
    result = loop_first(values=[1, 2, 3])
    assert type(result).__name__ == 'generator'

def test_loop_first_04_list_of_texts_values():
    result = loop_first(values=['a', 'b'])
    assert type(result).__name__ == 'generator'

def test_loop_first_05_none_input_values():
    result = loop_first(values=None)
    assert type(result).__name__ == 'generator'

def test_loop_first_06_single_element_values():
    result = loop_first(values=[1])
    assert type(result).__name__ == 'generator'

def test_loop_first_07_duplicate_elements_values():
    result = loop_first(values=[1, 1])
    assert type(result).__name__ == 'generator'

def test_loop_first_additional_08_edge_collection_values():
    result = loop_first(values=[2])
    assert type(result).__name__ == 'generator'

def test_loop_first_additional_09_edge_collection_values():
    result = loop_first(values=['x'])
    assert type(result).__name__ == 'generator'

def test_loop_first_additional_10_edge_collection_values():
    result = loop_first(values=['x', 'y'])
    assert type(result).__name__ == 'generator'
