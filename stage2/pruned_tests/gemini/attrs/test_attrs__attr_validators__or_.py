import pytest
from attr.validators import or_


def _is_int(inst, attr, val):
    if not isinstance(val, int) or isinstance(val, bool):
        raise ValueError("not int")


def _is_str(inst, attr, val):
    if not isinstance(val, str):
        raise ValueError("not str")


def _is_none(inst, attr, val):
    if val is not None:
        raise ValueError("not None")


def test_or_first_or_second_passes():
    v = or_(_is_int, _is_str)
    v(None, None, 10)
    v(None, None, "hello")


def test_or_all_fail_raises_value_error():
    v = or_(_is_int, _is_str)
    with pytest.raises(ValueError):
        v(None, None, 3.14)


def test_or_flattens_nested_or():
    inner = or_(_is_int, _is_str)
    outer = or_(inner, _is_none)
    assert len(outer.validators) == 3
    outer(None, None, None)
    outer(None, None, "ok")


def test_or_empty_raises():
    v = or_()
    with pytest.raises(ValueError):
        v(None, None, 1)
