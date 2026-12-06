import pytest

from attr.validators import or_


class _Attr:
    name = "x"


def is_int(inst, attr, value):
    if not isinstance(value, int):
        raise TypeError("not int")


def is_str(inst, attr, value):
    if not isinstance(value, str):
        raise TypeError("not str")


def is_positive(inst, attr, value):
    if value <= 0:
        raise ValueError("not positive")


def test_or_first_satisfied():
    v = or_(is_int, is_str)
    assert v(None, _Attr(), 1) is None


def test_or_second_satisfied():
    v = or_(is_int, is_str)
    assert v(None, _Attr(), "s") is None


def test_or_none_satisfied_raises_value_error():
    v = or_(is_int, is_str)
    with pytest.raises(ValueError):
        v(None, _Attr(), 1.5)


def test_or_error_message_mentions_value():
    v = or_(is_int, is_str)
    with pytest.raises(ValueError) as exc:
        v(None, _Attr(), 1.5)
    assert "1.5" in str(exc.value)


def test_or_stops_after_first_success():
    calls = []

    def ok(inst, attr, value):
        calls.append("ok")

    def other(inst, attr, value):
        calls.append("other")

    v = or_(ok, other)
    v(None, _Attr(), 1)
    assert calls == ["ok"]


def test_or_tries_all_until_success():
    calls = []

    def fail1(inst, attr, value):
        calls.append(1)
        raise ValueError

    def fail2(inst, attr, value):
        calls.append(2)
        raise TypeError

    def ok(inst, attr, value):
        calls.append(3)

    v = or_(fail1, fail2, ok)
    v(None, _Attr(), 0)
    assert calls == [1, 2, 3]


def test_or_empty_always_fails():
    v = or_()
    with pytest.raises(ValueError):
        v(None, _Attr(), 1)


def test_or_stores_tuple():
    v = or_(is_int, is_str)
    assert v.validators == (is_int, is_str)
    assert isinstance(v.validators, tuple)


def test_or_flattens_nested():
    inner = or_(is_int, is_str)
    outer = or_(inner, is_positive)
    assert outer.validators == (is_int, is_str, is_positive)


def test_or_flattens_deeply():
    v = or_(or_(is_int), or_(is_str, or_(is_positive)))
    assert v.validators == (is_int, is_str, is_positive)


def test_or_single_validator_failing():
    v = or_(is_positive)
    with pytest.raises(ValueError):
        v(None, _Attr(), -1)


def test_or_single_validator_passing():
    v = or_(is_positive)
    v(None, _Attr(), 5)


def test_or_catches_type_error_from_validator():
    # is_positive raises TypeError on comparing str with int
    v = or_(is_positive, is_str)
    v(None, _Attr(), "abc")


def test_or_repr_contains_validators():
    v = or_(is_int, is_str)
    r = repr(v)
    assert "is_int" in r and "is_str" in r
