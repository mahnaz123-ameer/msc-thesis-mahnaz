from requests._internal_utils import unicode_is_ascii
import json
import pytest


def test_unicode_is_ascii_01_normal_example():
    result = unicode_is_ascii(u_string='test')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'





def test_unicode_is_ascii_06_none_input_u_string():
    with pytest.raises(AssertionError):
        unicode_is_ascii(u_string=None)


def test_unicode_is_ascii_additional_08_edge_string_u_string():
    result = unicode_is_ascii(u_string='edge')
    assert type(result).__name__ == 'bool'


