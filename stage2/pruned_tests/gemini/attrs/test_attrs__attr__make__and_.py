import pytest
from attr._make import and_


def _positive(inst, attr, val):
    if val <= 0:
        raise ValueError("must be positive")


def _even(inst, attr, val):
    if val % 2 != 0:
        raise ValueError("must be even")


def _lt_ten(inst, attr, val):
    if val >= 10:
        raise ValueError("must be < 10")


def test_and_all_pass():
    v = and_(_positive, _even)
    v(None, None, 4)


def test_and_first_fails():
    v = and_(_positive, _even)
    with pytest.raises(ValueError, match="must be positive"):
        v(None, None, -2)


def test_and_second_fails():
    v = and_(_positive, _even)
    with pytest.raises(ValueError, match="must be even"):
        v(None, None, 3)


def test_and_flattens_nested_and():
    inner = and_(_positive, _even)
    outer = and_(inner, _lt_ten)
    assert len(outer._validators) == 3
    outer(None, None, 8)
    with pytest.raises(ValueError, match="must be < 10"):
        outer(None, None, 10)


def test_and_empty():
    v = and_()
    v(None, None, "anything")
