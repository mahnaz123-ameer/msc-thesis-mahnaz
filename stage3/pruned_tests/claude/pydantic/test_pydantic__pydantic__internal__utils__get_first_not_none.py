import pytest

from pydantic._internal._utils import get_first_not_none


def test_returns_first_when_not_none():
    assert get_first_not_none(1, 2) == 1


def test_returns_second_when_first_is_none():
    assert get_first_not_none(None, 2) == 2


def test_both_none_returns_none():
    assert get_first_not_none(None, None) is None


def test_second_none_returns_first():
    assert get_first_not_none("a", None) == "a"


@pytest.mark.parametrize("falsy", [0, "", False, [], {}, 0.0])
def test_falsy_first_value_is_returned(falsy):
    assert get_first_not_none(falsy, "fallback") is falsy


def test_returns_same_object_identity():
    obj = object()
    assert get_first_not_none(obj, 1) is obj


def test_returns_second_object_identity():
    obj = object()
    assert get_first_not_none(None, obj) is obj


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        get_first_not_none(1)


def test_too_many_arguments_raises_type_error():
    with pytest.raises(TypeError):
        get_first_not_none(1, 2, 3)
