from httpx._content import encode_content
import pytest


def test_encode_content_01_baseline_example():
    result = encode_content(content='hello')
    assert type(result).__name__ == 'tuple'


def test_encode_content_03_string_edge_content():
    with pytest.raises(TypeError):
        encode_content(content=None)








