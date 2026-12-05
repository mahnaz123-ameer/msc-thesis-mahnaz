from httpx._urlparse import encode_host
import pytest


def test_encode_host_01_baseline_example():
    result = encode_host(host='example.com')
    assert type(result).__name__ == 'str'

def test_encode_host_02_string_edge_host():
    result = encode_host(host='')
    assert type(result).__name__ == 'str'

def test_encode_host_03_string_edge_host():
    result = encode_host(host=None)
    assert type(result).__name__ == 'str'

def test_encode_host_04_string_edge_host():
    result = encode_host(host='x')
    assert type(result).__name__ == 'str'

def test_encode_host_05_string_edge_host():
    result = encode_host(host='test')
    assert type(result).__name__ == 'str'

def test_encode_host_06_string_edge_host():
    result = encode_host(host='__missing__')
    assert type(result).__name__ == 'str'

def test_encode_host_07_string_edge_host():
    result = encode_host(host='/')
    assert type(result).__name__ == 'str'

def test_encode_host_08_string_edge_host():
    result = encode_host(host='0')
    assert type(result).__name__ == 'str'

def test_encode_host_09_string_edge_host():
    result = encode_host(host='https://example.com')
    assert type(result).__name__ == 'str'

def test_encode_host_10_string_edge_host():
    result = encode_host(host='aaaaaaaaaaaaaaaaaaaa')
    assert type(result).__name__ == 'str'

def test_encode_host_11_string_edge_host():
    result = encode_host(host='invalid')
    assert type(result).__name__ == 'str'
