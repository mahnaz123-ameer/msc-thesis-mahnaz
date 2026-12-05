from httpx._urlparse import urlparse
import pytest


def test_urlparse_01_baseline_example():
    result = urlparse()
    assert type(result).__name__ == 'ParseResult'

def test_urlparse_02_url():
    result = urlparse(url='https://example.com')
    assert type(result).__name__ == 'ParseResult'

def test_urlparse_03_string_edge_url():
    with pytest.raises(TypeError):
        urlparse(url=None)

def test_urlparse_04_string_edge_url():
    result = urlparse(url='x')
    assert type(result).__name__ == 'ParseResult'

def test_urlparse_05_string_edge_url():
    result = urlparse(url='test')
    assert type(result).__name__ == 'ParseResult'

def test_urlparse_06_string_edge_url():
    result = urlparse(url='__missing__')
    assert type(result).__name__ == 'ParseResult'

def test_urlparse_07_string_edge_url():
    result = urlparse(url='/')
    assert type(result).__name__ == 'ParseResult'

def test_urlparse_08_string_edge_url():
    result = urlparse(url='0')
    assert type(result).__name__ == 'ParseResult'

def test_urlparse_09_string_edge_url():
    result = urlparse(url='aaaaaaaaaaaaaaaaaaaa')
    assert type(result).__name__ == 'ParseResult'

def test_urlparse_10_string_edge_url():
    result = urlparse(url='invalid')
    assert type(result).__name__ == 'ParseResult'

def test_urlparse_11_mapping_edge_kwargs():
    with pytest.raises(TypeError):
        urlparse(x=1)

def test_urlparse_12_mapping_edge_kwargs():
    with pytest.raises(KeyError):
        urlparse(items=[])

def test_urlparse_13_mapping_edge_kwargs():
    with pytest.raises(KeyError):
        urlparse(items={})

def test_urlparse_14_mapping_edge_kwargs():
    with pytest.raises(TypeError):
        urlparse(data=1)

def test_urlparse_15_mapping_edge_kwargs():
    with pytest.raises(KeyError):
        urlparse(a={'b': 1})

def test_urlparse_16_mapping_edge_kwargs():
    result = urlparse(x=None)
    assert type(result).__name__ == 'ParseResult'

def test_urlparse_17_combined_boundary_values():
    with pytest.raises(TypeError):
        urlparse(url='https://example.com', x=1)

def test_urlparse_18_combined_boundary_values():
    with pytest.raises(TypeError):
        urlparse(url=None, items={})

def test_urlparse_19_combined_boundary_values():
    with pytest.raises(KeyError):
        urlparse(url='x', a={'b': 1})

def test_urlparse_20_combined_boundary_values():
    with pytest.raises(KeyError):
        urlparse(url='__missing__', items=[])
