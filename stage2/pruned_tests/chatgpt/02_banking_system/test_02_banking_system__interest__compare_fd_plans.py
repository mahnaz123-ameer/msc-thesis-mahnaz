from interest import compare_fd_plans
import json
import pytest


def test_compare_fd_plans_01_normal_example():
    result = compare_fd_plans(principal=10000, plans=[])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_compare_fd_plans_02_zero_principal():
    result = compare_fd_plans(principal=0, plans=[])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_compare_fd_plans_03_one_principal():
    result = compare_fd_plans(principal=1, plans=[])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_compare_fd_plans_04_principal():
    result = compare_fd_plans(principal=10, plans=[])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_compare_fd_plans_05_principal():
    result = compare_fd_plans(principal=100, plans=[])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_compare_fd_plans_06_negative_principal():
    result = compare_fd_plans(principal=-1, plans=[])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_compare_fd_plans_07_lower_boundary_principal():
    result = compare_fd_plans(principal=9999, plans=[])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_compare_fd_plans_08_upper_boundary_principal():
    result = compare_fd_plans(principal=10001, plans=[])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_compare_fd_plans_09_list_of_numbers_plans():
    with pytest.raises(TypeError):
        compare_fd_plans(principal=10000, plans=[1, 2, 3])

def test_compare_fd_plans_10_list_of_texts_plans():
    with pytest.raises(ValueError):
        compare_fd_plans(principal=10000, plans=['a', 'b'])
