import typing

import pytest

from pydantic.types import conbytes
from pydantic import TypeAdapter, ValidationError


def test_returns_annotated_bytes():
    t = conbytes(min_length=1)
    assert typing.get_origin(t) is typing.Annotated
    assert typing.get_args(t)[0] is bytes


def test_no_constraints_accepts_any_bytes():
    ta = TypeAdapter(conbytes())
    assert ta.validate_python(b'') == b''
    assert ta.validate_python(b'hello') == b'hello'


def test_min_length_ok():
    ta = TypeAdapter(conbytes(min_length=3))
    assert ta.validate_python(b'abc') == b'abc'


def test_min_length_too_short():
    ta = TypeAdapter(conbytes(min_length=3))
    with pytest.raises(ValidationError) as exc_info:
        ta.validate_python(b'ab')
    assert exc_info.value.errors()[0]['type'] == 'bytes_too_short'


def test_max_length_ok():
    ta = TypeAdapter(conbytes(max_length=3))
    assert ta.validate_python(b'abc') == b'abc'


def test_max_length_too_long():
    ta = TypeAdapter(conbytes(max_length=3))
    with pytest.raises(ValidationError) as exc_info:
        ta.validate_python(b'abcd')
    assert exc_info.value.errors()[0]['type'] == 'bytes_too_long'


def test_min_and_max():
    ta = TypeAdapter(conbytes(min_length=2, max_length=4))
    assert ta.validate_python(b'ab') == b'ab'
    assert ta.validate_python(b'abcd') == b'abcd'
    with pytest.raises(ValidationError):
        ta.validate_python(b'a')
    with pytest.raises(ValidationError):
        ta.validate_python(b'abcde')


def test_zero_max_length():
    ta = TypeAdapter(conbytes(max_length=0))
    assert ta.validate_python(b'') == b''
    with pytest.raises(ValidationError):
        ta.validate_python(b'a')


def test_lax_mode_accepts_str():
    ta = TypeAdapter(conbytes())
    assert ta.validate_python('abc') == b'abc'


def test_strict_rejects_str():
    ta = TypeAdapter(conbytes(strict=True))
    with pytest.raises(ValidationError):
        ta.validate_python('abc')
    assert ta.validate_python(b'abc') == b'abc'


def test_strict_false_accepts_str():
    ta = TypeAdapter(conbytes(strict=False))
    assert ta.validate_python('x') == b'x'


def test_invalid_type_rejected():
    ta = TypeAdapter(conbytes())
    with pytest.raises(ValidationError):
        ta.validate_python(123)
    with pytest.raises(ValidationError):
        ta.validate_python(None)


def test_metadata_contents():
    t = conbytes(min_length=1, max_length=5, strict=True)
    meta = typing.get_args(t)[1:]
    reprs = [repr(m) for m in meta]
    assert any('Strict' in r for r in reprs)
    assert any('min_length=1' in r and 'max_length=5' in r for r in reprs)


def test_strict_none_metadata_is_none():
    t = conbytes()
    assert typing.get_args(t)[1] is None


def test_keyword_only():
    with pytest.raises(TypeError):
        conbytes(1, 2)


def test_in_model():
    from pydantic import BaseModel

    class M(BaseModel):
        data: conbytes(max_length=2)

    assert M(data=b'ok').data == b'ok'
    with pytest.raises(ValidationError):
        M(data=b'nope')
