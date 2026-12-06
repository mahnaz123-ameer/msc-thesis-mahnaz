from httpx._urlparse import percent_encoded
import json
import pytest


def test_percent_encoded_01_normal_example():
    result = percent_encoded(string='hello world', safe='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"hello%20world"'

def test_percent_encoded_02_empty_string_string():
    result = percent_encoded(string='', safe='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'


def test_percent_encoded_04_none_input_string():
    with pytest.raises(AttributeError):
        percent_encoded(string=None, safe='hello')




def test_percent_encoded_08_none_input_safe():
    with pytest.raises(TypeError):
        percent_encoded(string='hello world', safe=None)


