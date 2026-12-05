from black.handle_ipynb_magics import mask_cell
import json
import pytest


def test_mask_cell_01_normal_example():
    result = mask_cell(src='x = 1\n')
    assert type(result).__name__ == 'tuple'

def test_mask_cell_02_empty_string_src():
    result = mask_cell(src='')
    assert type(result).__name__ == 'tuple'

def test_mask_cell_03_missing_value_src():
    result = mask_cell(src='__missing__')
    assert type(result).__name__ == 'tuple'

def test_mask_cell_04_none_input_src():
    with pytest.raises(TypeError):
        mask_cell(src=None)

def test_mask_cell_05_alternate_value_src():
    result = mask_cell(src='x = 1\n_edge')
    assert type(result).__name__ == 'tuple'

def test_mask_cell_additional_06_edge_string_src():
    result = mask_cell(src='edge')
    assert type(result).__name__ == 'tuple'

def test_mask_cell_additional_07_edge_string_src():
    result = mask_cell(src='test')
    assert type(result).__name__ == 'tuple'

def test_mask_cell_additional_08_edge_string_src():
    result = mask_cell(src='unknown')
    assert type(result).__name__ == 'tuple'

def test_mask_cell_additional_09_edge_string_src():
    result = mask_cell(src='x')
    assert type(result).__name__ == 'tuple'

def test_mask_cell_additional_10_edge_string_src():
    result = mask_cell(src='A1')
    assert type(result).__name__ == 'tuple'
