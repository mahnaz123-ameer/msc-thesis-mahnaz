from pydantic._internal._generics import iter_contained_typevars
import json
import pytest


def test_iter_contained_typevars_01_normal_example():
    result = iter_contained_typevars(v=None)
    assert type(result).__name__ == 'generator'

def test_iter_contained_typevars_02_empty_value_v():
    result = iter_contained_typevars(v='')
    assert type(result).__name__ == 'generator'

def test_iter_contained_typevars_03_zero_value_v():
    result = iter_contained_typevars(v=0)
    assert type(result).__name__ == 'generator'

def test_iter_contained_typevars_additional_04_edge_value_v():
    result = iter_contained_typevars(v=1)
    assert type(result).__name__ == 'generator'

def test_iter_contained_typevars_additional_05_edge_value_v():
    result = iter_contained_typevars(v=[])
    assert type(result).__name__ == 'generator'

def test_iter_contained_typevars_additional_06_edge_value_v():
    result = iter_contained_typevars(v={})
    assert type(result).__name__ == 'generator'

def test_iter_contained_typevars_edge_07():
    result = iter_contained_typevars(v=-1)
    assert type(result).__name__ == 'generator'


def test_iter_contained_typevars_edge_08():
    result = iter_contained_typevars(v=1.5)
    assert type(result).__name__ == 'generator'


def test_iter_contained_typevars_edge_09():
    result = iter_contained_typevars(v=True)
    assert type(result).__name__ == 'generator'


def test_iter_contained_typevars_edge_10():
    result = iter_contained_typevars(v=False)
    assert type(result).__name__ == 'generator'
