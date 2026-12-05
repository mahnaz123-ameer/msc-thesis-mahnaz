from click.formatting import measure_table
import json
import pytest


def test_measure_table_01_normal_example():
    result = measure_table(rows=[])
    assert type(result).__name__ == 'tuple'

def test_measure_table_02_list_of_numbers_rows():
    with pytest.raises(TypeError):
        measure_table(rows=[1, 2, 3])

def test_measure_table_03_list_of_texts_rows():
    result = measure_table(rows=['a', 'b'])
    assert type(result).__name__ == 'tuple'

def test_measure_table_04_none_input_rows():
    with pytest.raises(TypeError):
        measure_table(rows=None)

def test_measure_table_05_single_element_rows():
    with pytest.raises(TypeError):
        measure_table(rows=[1])

def test_measure_table_06_duplicate_elements_rows():
    with pytest.raises(TypeError):
        measure_table(rows=[1, 1])

def test_measure_table_additional_07_edge_collection_rows():
    with pytest.raises(TypeError):
        measure_table(rows=[2])

def test_measure_table_additional_08_edge_collection_rows():
    result = measure_table(rows=['x'])
    assert type(result).__name__ == 'tuple'

def test_measure_table_additional_09_edge_collection_rows():
    result = measure_table(rows=['x', 'y'])
    assert type(result).__name__ == 'tuple'

def test_measure_table_additional_10_edge_collection_rows():
    with pytest.raises(TypeError):
        measure_table(rows=[0])
