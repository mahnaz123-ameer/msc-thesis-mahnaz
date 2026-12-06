from requests.utils import prepend_scheme_if_needed
import json
import pytest



def test_prepend_scheme_if_needed_02_example_url():
    result = prepend_scheme_if_needed(url='https://example.com', new_scheme='http')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"https://example.com"'



def test_prepend_scheme_if_needed_05_none_input_url():
    result = prepend_scheme_if_needed(url=None, new_scheme='http')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"http://"'





