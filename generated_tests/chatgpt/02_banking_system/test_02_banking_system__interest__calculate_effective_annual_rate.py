from interest import calculate_effective_annual_rate
import json
import pytest


def test_calculate_effective_annual_rate_01_normal_example():
    result = calculate_effective_annual_rate(nominal_rate=5.5, compounds_per_year=2026)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '5.654'

def test_calculate_effective_annual_rate_02_zero_nominal_rate():
    result = calculate_effective_annual_rate(nominal_rate=0, compounds_per_year=2026)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_effective_annual_rate_03_one_nominal_rate():
    result = calculate_effective_annual_rate(nominal_rate=1, compounds_per_year=2026)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.005'

def test_calculate_effective_annual_rate_04_nominal_rate():
    result = calculate_effective_annual_rate(nominal_rate=10, compounds_per_year=2026)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10.5168'

def test_calculate_effective_annual_rate_05_nominal_rate():
    result = calculate_effective_annual_rate(nominal_rate=100, compounds_per_year=2026)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '171.7611'

def test_calculate_effective_annual_rate_06_negative_nominal_rate():
    result = calculate_effective_annual_rate(nominal_rate=-1, compounds_per_year=2026)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_effective_annual_rate_07_lower_boundary_nominal_rate():
    result = calculate_effective_annual_rate(nominal_rate=4.5, compounds_per_year=2026)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '4.6027'

def test_calculate_effective_annual_rate_08_upper_boundary_nominal_rate():
    result = calculate_effective_annual_rate(nominal_rate=6.5, compounds_per_year=2026)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '6.7158'

def test_calculate_effective_annual_rate_09_zero_compounds_per_year():
    result = calculate_effective_annual_rate(nominal_rate=5.5, compounds_per_year=0)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_effective_annual_rate_10_one_compounds_per_year():
    result = calculate_effective_annual_rate(nominal_rate=5.5, compounds_per_year=1)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '5.5'
