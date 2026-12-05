from fastapi.dependencies.utils import get_stream_item_type
import json
import pytest


def test_get_stream_item_type_01_normal_example():
    result = get_stream_item_type(annotation=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_stream_item_type_02_empty_value_annotation():
    result = get_stream_item_type(annotation='')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_stream_item_type_03_zero_value_annotation():
    result = get_stream_item_type(annotation=0)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_stream_item_type_additional_04_edge_value_annotation():
    result = get_stream_item_type(annotation=1)
    assert type(result).__name__ == 'NoneType'

def test_get_stream_item_type_additional_05_edge_value_annotation():
    result = get_stream_item_type(annotation=[])
    assert type(result).__name__ == 'NoneType'

def test_get_stream_item_type_additional_06_edge_value_annotation():
    result = get_stream_item_type(annotation={})
    assert type(result).__name__ == 'NoneType'

def test_get_stream_item_type_edge_07():
    result = get_stream_item_type(annotation=-1)
    assert type(result).__name__ == 'NoneType'


def test_get_stream_item_type_edge_08():
    result = get_stream_item_type(annotation=1.5)
    assert type(result).__name__ == 'NoneType'


def test_get_stream_item_type_edge_09():
    result = get_stream_item_type(annotation=True)
    assert type(result).__name__ == 'NoneType'


def test_get_stream_item_type_edge_10():
    result = get_stream_item_type(annotation=False)
    assert type(result).__name__ == 'NoneType'
