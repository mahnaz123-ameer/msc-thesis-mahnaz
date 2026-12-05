from doctor import calculate_experience_level
import json
import pytest


def test_calculate_experience_level_01_normal_example():
    result = calculate_experience_level(experience_years=15)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Expert"'

def test_calculate_experience_level_02_experience_years():
    result = calculate_experience_level(experience_years=2)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Junior"'

def test_calculate_experience_level_03_zero_experience_years():
    result = calculate_experience_level(experience_years=0)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Junior"'

def test_calculate_experience_level_04_one_experience_years():
    result = calculate_experience_level(experience_years=1)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Junior"'

def test_calculate_experience_level_05_experience_years():
    result = calculate_experience_level(experience_years=10)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Senior"'

def test_calculate_experience_level_06_experience_years():
    result = calculate_experience_level(experience_years=100)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Expert"'

def test_calculate_experience_level_07_negative_experience_years():
    result = calculate_experience_level(experience_years=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_experience_level_08_lower_boundary_experience_years():
    result = calculate_experience_level(experience_years=14)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Senior"'

def test_calculate_experience_level_09_upper_boundary_experience_years():
    result = calculate_experience_level(experience_years=16)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Expert"'

def test_calculate_experience_level_additional_10_boundary_value_experience_ye():
    result = calculate_experience_level(experience_years=3)
    assert type(result).__name__ == 'str'
