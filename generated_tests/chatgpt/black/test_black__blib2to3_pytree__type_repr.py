from blib2to3.pytree import type_repr
import json
import pytest


def test_type_repr_01_normal_example():
    result = type_repr(type_num=1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1'

def test_type_repr_02_zero_type_num():
    result = type_repr(type_num=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_type_repr_03_type_num():
    result = type_repr(type_num=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10'

def test_type_repr_04_type_num():
    result = type_repr(type_num=100)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '100'

def test_type_repr_05_negative_type_num():
    result = type_repr(type_num=-1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '-1'

def test_type_repr_06_upper_boundary_type_num():
    result = type_repr(type_num=2)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '2'

def test_type_repr_additional_07_boundary_value_type_num():
    result = type_repr(type_num=3)
    assert type(result).__name__ == 'int'

def test_type_repr_additional_08_boundary_value_type_num():
    result = type_repr(type_num=7)
    assert type(result).__name__ == 'int'

def test_type_repr_additional_09_boundary_value_type_num():
    result = type_repr(type_num=1000)
    assert type(result).__name__ == 'int'

def test_type_repr_additional_10_boundary_value_type_num():
    result = type_repr(type_num=0.5)
    assert type(result).__name__ == 'float'
