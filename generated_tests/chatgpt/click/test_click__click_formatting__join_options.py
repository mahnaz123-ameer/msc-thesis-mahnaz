from click.formatting import join_options
import json
import pytest


def test_join_options_01_normal_example():
    result = join_options(options=['hello'])
    assert type(result).__name__ == 'tuple'

def test_join_options_02_empty_list_options():
    result = join_options(options=[])
    assert type(result).__name__ == 'tuple'

def test_join_options_03_list_of_numbers_options():
    with pytest.raises(TypeError):
        join_options(options=[1, 2, 3])

def test_join_options_04_list_of_texts_options():
    result = join_options(options=['a', 'b'])
    assert type(result).__name__ == 'tuple'

def test_join_options_05_none_input_options():
    with pytest.raises(TypeError):
        join_options(options=None)

def test_join_options_06_single_element_options():
    with pytest.raises(TypeError):
        join_options(options=[1])

def test_join_options_07_duplicate_elements_options():
    with pytest.raises(TypeError):
        join_options(options=[1, 1])

def test_join_options_additional_08_edge_collection_options():
    with pytest.raises(TypeError):
        join_options(options=[2])

def test_join_options_additional_09_edge_collection_options():
    result = join_options(options=['x'])
    assert type(result).__name__ == 'tuple'

def test_join_options_additional_10_edge_collection_options():
    result = join_options(options=['x', 'y'])
    assert type(result).__name__ == 'tuple'
