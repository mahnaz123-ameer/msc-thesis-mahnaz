from httpx._content import encode_response
import json
import pytest


def test_encode_response_01_normal_example():
    result = encode_response()
    assert type(result).__name__ == 'tuple'

def test_encode_response_02_default_text():
    result = encode_response(text=None)
    assert type(result).__name__ == 'tuple'

def test_encode_response_03_empty_string_text():
    result = encode_response(text='')
    assert type(result).__name__ == 'tuple'

def test_encode_response_04_missing_value_text():
    result = encode_response(text='__missing__')
    assert type(result).__name__ == 'tuple'

def test_encode_response_05_alternate_value_text():
    result = encode_response(text='hello world_edge')
    assert type(result).__name__ == 'tuple'

def test_encode_response_06_default_html():
    result = encode_response(html=None)
    assert type(result).__name__ == 'tuple'

def test_encode_response_07_empty_string_html():
    result = encode_response(html='')
    assert type(result).__name__ == 'tuple'

def test_encode_response_08_missing_value_html():
    result = encode_response(html='__missing__')
    assert type(result).__name__ == 'tuple'

def test_encode_response_09_alternate_value_html():
    result = encode_response(html='<p>Hello</p>_edge')
    assert type(result).__name__ == 'tuple'

def test_encode_response_10_empty_value_json():
    result = encode_response(json='')
    assert type(result).__name__ == 'tuple'
