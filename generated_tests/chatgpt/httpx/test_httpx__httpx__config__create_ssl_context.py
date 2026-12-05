from httpx._config import create_ssl_context
import pytest


def test_create_ssl_context_01_baseline_example():
    result = create_ssl_context()
    assert type(result).__name__ == 'SSLContext'

def test_create_ssl_context_02_string_edge_verify():
    result = create_ssl_context(verify='')
    assert type(result).__name__ == 'SSLContext'

def test_create_ssl_context_03_string_edge_verify():
    result = create_ssl_context(verify=None)
    assert type(result).__name__ == 'NoneType'

def test_create_ssl_context_04_string_edge_verify():
    with pytest.raises(Exception):
        create_ssl_context(verify='x')

def test_create_ssl_context_05_string_edge_verify():
    with pytest.raises(Exception):
        create_ssl_context(verify='test')

def test_create_ssl_context_06_string_edge_verify():
    with pytest.raises(Exception):
        create_ssl_context(verify='__missing__')

def test_create_ssl_context_07_string_edge_verify():
    result = create_ssl_context(verify='/')
    assert type(result).__name__ == 'SSLContext'

def test_create_ssl_context_08_string_edge_verify():
    with pytest.raises(Exception):
        create_ssl_context(verify='0')

def test_create_ssl_context_09_string_edge_verify():
    with pytest.raises(Exception):
        create_ssl_context(verify='https://example.com')

def test_create_ssl_context_10_string_edge_verify():
    with pytest.raises(Exception):
        create_ssl_context(verify='aaaaaaaaaaaaaaaaaaaa')

def test_create_ssl_context_11_string_edge_verify():
    with pytest.raises(Exception):
        create_ssl_context(verify='invalid')

def test_create_ssl_context_12_generic_edge_cert():
    result = create_ssl_context(cert='')
    assert type(result).__name__ == 'SSLContext'

def test_create_ssl_context_13_generic_edge_cert():
    result = create_ssl_context(cert=0)
    assert type(result).__name__ == 'SSLContext'

def test_create_ssl_context_14_generic_edge_cert():
    with pytest.raises(TypeError):
        create_ssl_context(cert=1)

def test_create_ssl_context_15_generic_edge_cert():
    result = create_ssl_context(cert=[])
    assert type(result).__name__ == 'SSLContext'

def test_create_ssl_context_16_generic_edge_cert():
    result = create_ssl_context(cert={})
    assert type(result).__name__ == 'SSLContext'

def test_create_ssl_context_17_generic_edge_cert():
    with pytest.raises(Exception):
        create_ssl_context(cert='x')

def test_create_ssl_context_18_no_trust_env():
    result = create_ssl_context(trust_env=False)
    assert type(result).__name__ == 'SSLContext'

def test_create_ssl_context_19_boolean_edge_trust_env():
    result = create_ssl_context(trust_env=None)
    assert type(result).__name__ == 'SSLContext'

def test_create_ssl_context_20_boolean_edge_trust_env():
    result = create_ssl_context(trust_env='true')
    assert type(result).__name__ == 'SSLContext'
