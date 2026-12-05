import re

import pytest

from pydantic._internal._validators import pattern_str_validator


def test_compiled_str_pattern_returned():
    p = re.compile('abc')
    assert pattern_str_validator(p) is p


def test_str_compiled():
    result = pattern_str_validator(r'^\w+@\w+$')
    assert isinstance(result, re.Pattern)
    assert result.pattern == r'^\w+@\w+$'
    assert result.match('a@b')


def test_empty_str():
    result = pattern_str_validator('')
    assert result.pattern == ''


def test_unicode_pattern():
    result = pattern_str_validator('é+')
    assert result.match('ééé')


def test_compiled_bytes_pattern_rejected():
    with pytest.raises(Exception) as exc_info:
        pattern_str_validator(re.compile(b'abc'))
    err = exc_info.value
    assert type(err).__name__ == 'PydanticCustomError'
    assert err.type == 'pattern_str_type'
    assert 'Input should be a string pattern' in str(err)


def test_bytes_rejected():
    with pytest.raises(Exception) as exc_info:
        pattern_str_validator(b'abc')
    assert exc_info.value.type == 'pattern_str_type'


@pytest.mark.parametrize('value', [1, 2.0, None, ['a'], object(), bytearray(b'a')])
def test_other_types_rejected(value):
    with pytest.raises(Exception) as exc_info:
        pattern_str_validator(value)
    err = exc_info.value
    assert err.type == 'pattern_type'
    assert 'Input should be a valid pattern' in str(err)


def test_invalid_regex_raises():
    with pytest.raises(Exception) as exc_info:
        pattern_str_validator('[a-')
    assert not isinstance(exc_info.value, TypeError)


def test_flags_kept():
    p = re.compile('x', re.MULTILINE)
    assert pattern_str_validator(p).flags & re.MULTILINE


def test_positional_only():
    with pytest.raises(TypeError):
        pattern_str_validator(input_value='a')
