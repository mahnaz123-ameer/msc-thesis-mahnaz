from interest import calculate_penalty_for_early_fd_withdrawal
import json
import pytest


def test_calculate_penalty_for_early_fd_withdrawal_01_normal_example():
    result = calculate_penalty_for_early_fd_withdrawal(principal=10000, rate=5.5, months_held=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '375.0'

def test_calculate_penalty_for_early_fd_withdrawal_02_zero_principal():
    result = calculate_penalty_for_early_fd_withdrawal(principal=0, rate=5.5, months_held=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_penalty_for_early_fd_withdrawal_03_one_principal():
    result = calculate_penalty_for_early_fd_withdrawal(principal=1, rate=5.5, months_held=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.04'

def test_calculate_penalty_for_early_fd_withdrawal_04_principal():
    result = calculate_penalty_for_early_fd_withdrawal(principal=10, rate=5.5, months_held=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.38'

def test_calculate_penalty_for_early_fd_withdrawal_05_principal():
    result = calculate_penalty_for_early_fd_withdrawal(principal=100, rate=5.5, months_held=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '3.75'

def test_calculate_penalty_for_early_fd_withdrawal_06_negative_principal():
    result = calculate_penalty_for_early_fd_withdrawal(principal=-1, rate=5.5, months_held=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_penalty_for_early_fd_withdrawal_07_lower_boundary_principal():
    result = calculate_penalty_for_early_fd_withdrawal(principal=9999, rate=5.5, months_held=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '374.96'

def test_calculate_penalty_for_early_fd_withdrawal_08_upper_boundary_principal():
    result = calculate_penalty_for_early_fd_withdrawal(principal=10001, rate=5.5, months_held=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '375.04'

def test_calculate_penalty_for_early_fd_withdrawal_09_zero_rate():
    result = calculate_penalty_for_early_fd_withdrawal(principal=10000, rate=0, months_held=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_penalty_for_early_fd_withdrawal_10_one_rate():
    result = calculate_penalty_for_early_fd_withdrawal(principal=10000, rate=1, months_held=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'
