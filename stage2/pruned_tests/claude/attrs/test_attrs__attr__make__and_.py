import pytest

from attr._make import and_


class _Attr:
    def __init__(self, name="x"):
        self.name = name


def _recorder(log, tag):
    def v(inst, attr, value):
        log.append((tag, inst, attr, value))
    return v


def test_and_runs_all_validators_in_order():
    log = []
    v = and_(_recorder(log, "a"), _recorder(log, "b"), _recorder(log, "c"))
    a = _Attr()
    v(None, a, 42)
    assert [t[0] for t in log] == ["a", "b", "c"]
    assert all(t[3] == 42 for t in log)
    assert all(t[2] is a for t in log)


def test_and_passes_instance_through():
    log = []
    inst = object()
    v = and_(_recorder(log, "a"))
    v(inst, _Attr(), "val")
    assert log[0][1] is inst


def test_and_no_validators_is_noop():
    v = and_()
    assert v(None, _Attr(), 1) is None
    assert v._validators == ()


def test_and_single_validator():
    log = []
    f = _recorder(log, "only")
    v = and_(f)
    assert v._validators == (f,)
    v(None, _Attr(), 0)
    assert len(log) == 1


def test_and_stores_validators_as_tuple():
    f1 = lambda i, a, v: None
    f2 = lambda i, a, v: None
    v = and_(f1, f2)
    assert isinstance(v._validators, tuple)
    assert v._validators == (f1, f2)


def test_and_flattens_nested_and_validators():
    f1 = lambda i, a, v: None
    f2 = lambda i, a, v: None
    f3 = lambda i, a, v: None
    inner = and_(f1, f2)
    outer = and_(inner, f3)
    assert outer._validators == (f1, f2, f3)


def test_and_flattens_deeply_nested():
    f1 = lambda i, a, v: None
    f2 = lambda i, a, v: None
    f3 = lambda i, a, v: None
    nested = and_(and_(f1), and_(f2, and_(f3)))
    assert nested._validators == (f1, f2, f3)


def test_and_flattening_empty_inner():
    f1 = lambda i, a, v: None
    v = and_(and_(), f1)
    assert v._validators == (f1,)


def test_and_duplicate_validators_kept():
    f = lambda i, a, v: None
    v = and_(f, f)
    assert v._validators == (f, f)


def test_and_stops_on_first_exception():
    log = []

    def bad(inst, attr, value):
        raise ValueError("boom")

    v = and_(_recorder(log, "a"), bad, _recorder(log, "c"))
    with pytest.raises(ValueError, match="boom"):
        v(None, _Attr(), 1)
    assert [t[0] for t in log] == ["a"]


def test_and_propagates_type_error():
    def bad(inst, attr, value):
        raise TypeError("wrong type")

    v = and_(bad)
    with pytest.raises(TypeError):
        v(None, _Attr(), "x")


def test_and_returns_new_object_each_call():
    f = lambda i, a, v: None
    assert and_(f) is not and_(f)


def test_and_equal_for_same_validators():
    f = lambda i, a, v: None
    assert and_(f) == and_(f)


def test_and_non_callable_fails_when_invoked():
    v = and_(42)
    with pytest.raises(TypeError):
        v(None, _Attr(), 1)


def test_and_result_is_callable():
    assert callable(and_())
