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



def test_encode_response_06_default_html():
    result = encode_response(html=None)
    assert type(result).__name__ == 'tuple'

def test_encode_response_07_empty_string_html():
    result = encode_response(html='')
    assert type(result).__name__ == 'tuple'



def test_encode_response_10_empty_value_json():
    result = encode_response(json='')
    assert type(result).__name__ == 'tuple'
