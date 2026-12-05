from rich.protocol import is_renderable
import json
import pytest


def test_is_renderable_01_normal_example():
    result = is_renderable(check_object=None)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_renderable_02_empty_value_check_object():
    result = is_renderable(check_object='')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_is_renderable_03_zero_value_check_object():
    result = is_renderable(check_object=0)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_renderable_additional_04_edge_value_check_object():
    result = is_renderable(check_object=1)
    assert type(result).__name__ == 'bool'

def test_is_renderable_additional_05_edge_value_check_object():
    result = is_renderable(check_object=[])
    assert type(result).__name__ == 'bool'

def test_is_renderable_additional_06_edge_value_check_object():
    result = is_renderable(check_object={})
    assert type(result).__name__ == 'bool'

def test_is_renderable_edge_07():
    result = is_renderable(check_object=-1)
    assert type(result).__name__ == 'bool'


def test_is_renderable_edge_08():
    result = is_renderable(check_object=1.5)
    assert type(result).__name__ == 'bool'


def test_is_renderable_edge_09():
    result = is_renderable(check_object=True)
    assert type(result).__name__ == 'bool'


def test_is_renderable_edge_10():
    result = is_renderable(check_object=False)
    assert type(result).__name__ == 'bool'
