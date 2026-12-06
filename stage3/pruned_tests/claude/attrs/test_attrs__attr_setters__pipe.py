import pytest

import attr
from attr.setters import pipe


def test_no_setters_returns_new_value_unchanged():
    p = pipe()
    sentinel = object()
    assert p(None, None, sentinel) is sentinel


def test_single_setter_result_returned():
    p = pipe(lambda i, a, v: v + 1)
    assert p(None, None, 1) == 2


def test_setters_chained_in_order():
    p = pipe(lambda i, a, v: v + 1, lambda i, a, v: v * 10)
    assert p(None, None, 1) == 20


def test_order_matters():
    p = pipe(lambda i, a, v: v * 10, lambda i, a, v: v + 1)
    assert p(None, None, 1) == 11


def test_instance_and_attribute_passed_through():
    received = []

    def s1(inst, attrib, v):
        received.append((inst, attrib, v))
        return v + "a"

    def s2(inst, attrib, v):
        received.append((inst, attrib, v))
        return v + "b"

    inst, attrib = object(), object()
    assert pipe(s1, s2)(inst, attrib, "") == "ab"
    assert received == [(inst, attrib, ""), (inst, attrib, "a")]


def test_returns_callable_each_call_independent():
    p1 = pipe(lambda i, a, v: 1)
    p2 = pipe(lambda i, a, v: 2)
    assert callable(p1)
    assert p1(None, None, 0) == 1
    assert p2(None, None, 0) == 2


def test_setter_returning_none_propagates():
    p = pipe(lambda i, a, v: None, lambda i, a, v: v)
    assert p(None, None, 5) is None


def test_exception_from_setter_propagates_and_stops_chain():
    calls = []

    def boom(i, a, v):
        raise ValueError("bad")

    def after(i, a, v):
        calls.append(v)
        return v

    with pytest.raises(ValueError, match="bad"):
        pipe(boom, after)(None, None, 1)
    assert calls == []


def test_non_callable_setter_raises_type_error_on_call():
    p = pipe(42)
    with pytest.raises(TypeError):
        p(None, None, 1)


def test_wrong_number_of_args_raises():
    p = pipe(lambda i, a, v: v)
    with pytest.raises(TypeError):
        p(None, 1)


def test_integration_with_attrs_class():
    @attr.s(on_setattr=pipe(attr.setters.convert, attr.setters.validate))
    class C:
        x = attr.ib(converter=int, validator=attr.validators.instance_of(int))

    c = C("1")
    c.x = "42"
    assert c.x == 42


def test_integration_validate_failure():
    @attr.s(on_setattr=pipe(attr.setters.validate))
    class C:
        x = attr.ib(validator=attr.validators.instance_of(int))

    c = C(1)
    with pytest.raises(TypeError):
        c.x = "nope"
    assert c.x == 1
