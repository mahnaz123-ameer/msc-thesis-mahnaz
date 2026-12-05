from rich._pick import pick_bool
import json
import pytest


def test_pick_bool_01_normal_example():
    with pytest.raises(AssertionError):
        pick_bool()

def test_pick_bool_02_one_value_values():
    result = pick_bool('hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"hello"'

def test_pick_bool_03_two_values_values():
    result = pick_bool('hello', 'world')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"hello"'

def test_pick_bool_04_duplicate_elements_values():
    result = pick_bool(1, 1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1'

def test_pick_bool_additional_05_edge_collection_values():
    result = pick_bool(2)
    assert type(result).__name__ == 'int'

def test_pick_bool_additional_06_edge_collection_values():
    result = pick_bool('x')
    assert type(result).__name__ == 'str'

def test_pick_bool_additional_07_edge_collection_values():
    result = pick_bool('x', 'y')
    assert type(result).__name__ == 'str'

def test_pick_bool_additional_08_edge_collection_values():
    result = pick_bool(0)
    assert type(result).__name__ == 'int'

def test_pick_bool_additional_09_edge_collection_values():
    result = pick_bool('missing')
    assert type(result).__name__ == 'str'

def test_pick_bool_additional_10_edge_collection_values():
    result = pick_bool(1, 2, 3)
    assert type(result).__name__ == 'int'
