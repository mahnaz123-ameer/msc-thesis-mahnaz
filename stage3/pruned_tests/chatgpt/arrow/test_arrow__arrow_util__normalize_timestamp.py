from arrow.util import normalize_timestamp
import json
import pytest


def test_normalize_timestamp_01_normal_example():
    result = normalize_timestamp(timestamp=1591161115.194556)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1591161115.194556'

def test_normalize_timestamp_02_from_the_library_s_tests_timestamp():
    result = normalize_timestamp(timestamp=1591161115194)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1591161115.194'

def test_normalize_timestamp_03_from_the_library_s_tests_timestamp():
    result = normalize_timestamp(timestamp=1591161115194556)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1591161115.194556'


def test_normalize_timestamp_05_zero_timestamp():
    result = normalize_timestamp(timestamp=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'




def test_normalize_timestamp_09_negative_timestamp():
    result = normalize_timestamp(timestamp=-1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '-1'

