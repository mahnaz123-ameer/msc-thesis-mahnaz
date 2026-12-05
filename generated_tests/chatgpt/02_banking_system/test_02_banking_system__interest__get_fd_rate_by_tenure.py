from interest import get_fd_rate_by_tenure
import json
import pytest


def test_get_fd_rate_by_tenure_01_normal_example():
    result = get_fd_rate_by_tenure(tenure_months=36)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '7.5'

def test_get_fd_rate_by_tenure_02_tenure_months():
    result = get_fd_rate_by_tenure(tenure_months=12)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '6.5'

def test_get_fd_rate_by_tenure_03_zero_tenure_months():
    result = get_fd_rate_by_tenure(tenure_months=0)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_fd_rate_by_tenure_04_one_tenure_months():
    result = get_fd_rate_by_tenure(tenure_months=1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_fd_rate_by_tenure_05_tenure_months():
    result = get_fd_rate_by_tenure(tenure_months=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '6.0'

def test_get_fd_rate_by_tenure_06_tenure_months():
    result = get_fd_rate_by_tenure(tenure_months=100)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '7.5'

def test_get_fd_rate_by_tenure_07_negative_tenure_months():
    result = get_fd_rate_by_tenure(tenure_months=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_fd_rate_by_tenure_08_lower_boundary_tenure_months():
    result = get_fd_rate_by_tenure(tenure_months=35)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '7.0'

def test_get_fd_rate_by_tenure_09_upper_boundary_tenure_months():
    result = get_fd_rate_by_tenure(tenure_months=37)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '7.5'

def test_get_fd_rate_by_tenure_additional_10_boundary_value_tenure_months():
    result = get_fd_rate_by_tenure(tenure_months=2)
    assert type(result).__name__ == 'NoneType'
