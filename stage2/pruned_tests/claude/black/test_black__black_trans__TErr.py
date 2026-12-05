import pytest

from black.rusty import Err, Ok
from black.trans import CannotTransform, TErr


def test_returns_err_instance():
    result = TErr("failed")
    assert isinstance(result, Err)
    assert not isinstance(result, Ok)


def test_wraps_cannot_transform():
    result = TErr("failed")
    exc = result.err()
    assert isinstance(exc, CannotTransform)


def test_message_preserved():
    exc = TErr("some reason").err()
    assert str(exc) == "some reason"
    assert exc.args == ("some reason",)


def test_empty_message():
    exc = TErr("").err()
    assert isinstance(exc, CannotTransform)
    assert str(exc) == ""


def test_multiline_message():
    exc = TErr("line1\nline2").err()
    assert str(exc) == "line1\nline2"


def test_each_call_creates_new_exception():
    a = TErr("x").err()
    b = TErr("x").err()
    assert a is not b


def test_cannot_transform_is_exception_and_can_be_raised():
    exc = TErr("boom").err()
    assert isinstance(exc, Exception)
    with pytest.raises(CannotTransform, match="boom"):
        raise exc


def test_non_string_message_still_wrapped():
    exc = TErr(123).err()
    assert exc.args == (123,)


def test_missing_argument_raises():
    with pytest.raises(TypeError):
        TErr()
