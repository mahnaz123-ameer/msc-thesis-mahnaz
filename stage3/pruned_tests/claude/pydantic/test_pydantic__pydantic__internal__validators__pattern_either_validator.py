import re

import pytest

from pydantic._internal._validators import pattern_either_validator


def test_compiled_str_pattern_returned_as_is():
    p = re.compile(r'\d+')
    assert pattern_either_validator(p) is p


def test_compiled_bytes_pattern_returned_as_is():
    p = re.compile(rb'\d+')
    assert pattern_either_validator(p) is p


def test_str_is_compiled():
    result = pattern_either_validator(r'^a+b$')
    assert isinstance(result, re.Pattern)
    assert result.pattern == r'^a+b$'
    assert result.match('aaab')
    assert not result.match('b')


def test_bytes_is_compiled():
    result = pattern_either_validator(rb'^x\d$')
    assert isinstance(result, re.Pattern)
    assert result.pattern == rb'^x\d$'
    assert result.match(b'x1')


def test_empty_string():
    result = pattern_either_validator('')
    assert isinstance(result, re.Pattern)
    assert result.match('anything')


def test_empty_bytes():
    result = pattern_either_validator(b'')
    assert result.pattern == b''


def test_flags_preserved_on_compiled_pattern():
    p = re.compile('abc', re.IGNORECASE)
    result = pattern_either_validator(p)
    assert result.flags & re.IGNORECASE
    assert result.match('ABC')


def test_invalid_regex_raises():
    with pytest.raises(Exception) as exc_info:
        pattern_either_validator('(unclosed')
    assert not isinstance(exc_info.value, TypeError)


def test_invalid_bytes_regex_raises():
    with pytest.raises(Exception):
        pattern_either_validator(b'[abc')


@pytest.mark.parametrize('value', [123, 1.5, None, ['a'], {'a': 1}, object()])
def test_invalid_types_raise_pattern_type(value):
    with pytest.raises(Exception) as exc_info:
        pattern_either_validator(value)
    err = exc_info.value
    assert type(err).__name__ == 'PydanticCustomError'
    assert err.type == 'pattern_type'
    assert 'Input should be a valid pattern' in str(err)


def test_bytearray_rejected():
    with pytest.raises(Exception) as exc_info:
        pattern_either_validator(bytearray(b'abc'))
    assert exc_info.value.type == 'pattern_type'


def test_positional_only():
    with pytest.raises(TypeError):
        pattern_either_validator(input_value='abc')
