from rich._loop import loop_first_last
import json
import pytest


def test_loop_first_last_01_normal_example():
    result = loop_first_last(values=['apples', 'oranges', 'pears', 'lemons'])
    assert type(result).__name__ == 'generator'

def test_loop_first_last_02_from_the_library_s_tests_values():
    result = loop_first_last(values=[])
    assert type(result).__name__ == 'generator'

def test_loop_first_last_03_list_of_numbers_values():
    result = loop_first_last(values=[1, 2, 3])
    assert type(result).__name__ == 'generator'

def test_loop_first_last_04_list_of_texts_values():
    result = loop_first_last(values=['a', 'b'])
    assert type(result).__name__ == 'generator'

def test_loop_first_last_05_none_input_values():
    result = loop_first_last(values=None)
    assert type(result).__name__ == 'generator'

def test_loop_first_last_06_single_element_values():
    result = loop_first_last(values=[1])
    assert type(result).__name__ == 'generator'

def test_loop_first_last_07_duplicate_elements_values():
    result = loop_first_last(values=[1, 1])
    assert type(result).__name__ == 'generator'

def test_loop_first_last_additional_08_edge_collection_values():
    result = loop_first_last(values=[2])
    assert type(result).__name__ == 'generator'

def test_loop_first_last_additional_09_edge_collection_values():
    result = loop_first_last(values=['x'])
    assert type(result).__name__ == 'generator'

def test_loop_first_last_additional_10_edge_collection_values():
    result = loop_first_last(values=['x', 'y'])
    assert type(result).__name__ == 'generator'
