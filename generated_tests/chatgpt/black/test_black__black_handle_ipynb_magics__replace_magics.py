from black.handle_ipynb_magics import replace_magics
import json
import pytest


def test_replace_magics_01_normal_example():
    result = replace_magics(src='x = 1\n')
    assert type(result).__name__ == 'tuple'

def test_replace_magics_02_empty_string_src():
    result = replace_magics(src='')
    assert type(result).__name__ == 'tuple'

def test_replace_magics_03_missing_value_src():
    result = replace_magics(src='__missing__')
    assert type(result).__name__ == 'tuple'

def test_replace_magics_04_none_input_src():
    with pytest.raises(TypeError):
        replace_magics(src=None)

def test_replace_magics_05_alternate_value_src():
    result = replace_magics(src='x = 1\n_edge')
    assert type(result).__name__ == 'tuple'
