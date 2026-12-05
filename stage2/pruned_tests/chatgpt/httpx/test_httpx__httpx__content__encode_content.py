from httpx._content import encode_content
import pytest


def test_encode_content_01_baseline_example():
    result = encode_content(content='hello')
    assert type(result).__name__ == 'tuple'

def test_encode_content_02_string_edge_content():
    result = encode_content(content='')
    assert type(result).__name__ == 'tuple'

def test_encode_content_03_string_edge_content():
    with pytest.raises(TypeError):
        encode_content(content=None)

def test_encode_content_04_string_edge_content():
    result = encode_content(content='x')
    assert type(result).__name__ == 'tuple'

def test_encode_content_05_string_edge_content():
    result = encode_content(content='test')
    assert type(result).__name__ == 'tuple'

def test_encode_content_06_string_edge_content():
    result = encode_content(content='__missing__')
    assert type(result).__name__ == 'tuple'

def test_encode_content_07_string_edge_content():
    result = encode_content(content='/')
    assert type(result).__name__ == 'tuple'

def test_encode_content_08_string_edge_content():
    result = encode_content(content='0')
    assert type(result).__name__ == 'tuple'

def test_encode_content_09_string_edge_content():
    result = encode_content(content='https://example.com')
    assert type(result).__name__ == 'tuple'

def test_encode_content_10_string_edge_content():
    result = encode_content(content='aaaaaaaaaaaaaaaaaaaa')
    assert type(result).__name__ == 'tuple'

def test_encode_content_11_string_edge_content():
    result = encode_content(content='invalid')
    assert type(result).__name__ == 'tuple'
