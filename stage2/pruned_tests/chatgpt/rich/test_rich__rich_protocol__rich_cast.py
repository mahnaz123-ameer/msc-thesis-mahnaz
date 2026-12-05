from rich.protocol import rich_cast
import json
import pytest


def test_rich_cast_01_normal_example():
    result = rich_cast(renderable=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_rich_cast_02_empty_value_renderable():
    result = rich_cast(renderable='')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'

def test_rich_cast_03_zero_value_renderable():
    result = rich_cast(renderable=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_rich_cast_additional_04_edge_value_renderable():
    result = rich_cast(renderable=1)
    assert type(result).__name__ == 'int'

def test_rich_cast_additional_05_edge_value_renderable():
    result = rich_cast(renderable=[])
    assert type(result).__name__ == 'list'

def test_rich_cast_additional_06_edge_value_renderable():
    result = rich_cast(renderable={})
    assert type(result).__name__ == 'dict'

def test_rich_cast_edge_07():
    result = rich_cast(renderable=-1)
    assert type(result).__name__ == 'int'


def test_rich_cast_edge_08():
    result = rich_cast(renderable=1.5)
    assert type(result).__name__ == 'float'


def test_rich_cast_edge_09():
    result = rich_cast(renderable=True)
    assert type(result).__name__ == 'bool'


def test_rich_cast_edge_10():
    result = rich_cast(renderable=False)
    assert type(result).__name__ == 'bool'
