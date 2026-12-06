from httpx._urlparse import encode_host
import pytest



def test_encode_host_02_string_edge_host():
    result = encode_host(host='')
    assert type(result).__name__ == 'str'

def test_encode_host_03_string_edge_host():
    result = encode_host(host=None)
    assert type(result).__name__ == 'str'



def test_encode_host_06_string_edge_host():
    result = encode_host(host='__missing__')
    assert type(result).__name__ == 'str'





