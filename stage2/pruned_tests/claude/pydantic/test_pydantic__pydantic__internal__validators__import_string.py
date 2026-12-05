import collections
import math
import os.path

import pytest

from pydantic._internal._validators import import_string


def test_import_module():
    assert import_string('math') is math


def test_import_attribute_with_dot():
    assert import_string('math.cos') is math.cos


def test_import_attribute_with_colon():
    assert import_string('math:cos') is math.cos


def test_import_nested_module():
    assert import_string('os.path') is os.path


def test_import_class():
    assert import_string('collections.OrderedDict') is collections.OrderedDict


def test_import_nested_attribute_colon():
    assert import_string('os:path.join') is os.path.join


def test_non_string_returned_unchanged():
    obj = object()
    assert import_string(obj) is obj
    assert import_string(123) == 123
    assert import_string(None) is None
    assert import_string(math.cos) is math.cos


def test_bytes_returned_unchanged():
    assert import_string(b'math') == b'math'


def test_nonexistent_module_raises():
    with pytest.raises(Exception) as exc_info:
        import_string('this_module_does_not_exist_xyz')
    err = exc_info.value
    assert type(err).__name__ == 'PydanticCustomError'
    assert err.type == 'import_error'
    assert 'Invalid python path' in str(err)


def test_nonexistent_attribute_raises():
    with pytest.raises(Exception) as exc_info:
        import_string('math.not_a_function_xyz')
    assert 'Invalid python path' in str(exc_info.value)


def test_error_is_chained_from_import_error():
    with pytest.raises(Exception) as exc_info:
        import_string('nonexistent_pkg_abc.thing')
    assert isinstance(exc_info.value.__cause__, ImportError)


def test_empty_string_raises():
    with pytest.raises(Exception):
        import_string('')


def test_multiple_colons_raises():
    with pytest.raises(Exception):
        import_string('math:cos:sin')


def test_whitespace_stripped():
    assert import_string('  math  ') is math
