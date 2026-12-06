from httpx._urlparse import quote
import json
import pytest


def test_quote_01_normal_example():
    result = quote(string='hello world', safe='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"hello%20world"'



def test_quote_04_none_input_string():
    with pytest.raises(TypeError):
        quote(string=None, safe='hello')




def test_quote_08_none_input_safe():
    with pytest.raises(TypeError):
        quote(string='hello world', safe=None)


