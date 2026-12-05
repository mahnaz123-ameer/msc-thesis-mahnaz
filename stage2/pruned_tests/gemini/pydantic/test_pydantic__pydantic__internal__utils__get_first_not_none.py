import pytest
from pydantic._internal._utils import get_first_not_none


def test_first_is_not_none():
    # When 'a' is not None, it should be returned regardless of 'b'
    assert get_first_not_none(10, 20) == 10
    assert get_first_not_none("hello", "world") == "hello"
    assert get_first_not_none(False, True) is False
    assert get_first_not_none(0, 5) == 0


def test_first_is_none():
    # When 'a' is None, 'b' should be returned (whether 'b' is None or not)
    assert get_first_not_none(None, 20) == 20
    assert get_first_not_none(None, "world") == "world"
    assert get_first_not_none(None, None) is None


def test_edge_cases():
    # Various types and edge-case values
    class Dummy:
        pass

    obj1 = Dummy()
    obj2 = Dummy()

    assert get_first_not_none(obj1, obj2) is obj1
    assert get_first_not_none(None, obj2) is obj2
    assert get_first_not_none([], [1, 2, 3]) == []
    assert get_first_not_none(None, {}) == {}
