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
