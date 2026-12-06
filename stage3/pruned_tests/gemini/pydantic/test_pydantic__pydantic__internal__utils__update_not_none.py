import pytest
from pydantic._internal._utils import update_not_none


def test_update_not_none_filters_none():
    d = {"a": 1, "b": 2}
    update_not_none(d, a=10, b=None, c=3, d=None)
    assert d == {"a": 10, "b": 2, "c": 3}


def test_update_not_none_empty_and_falsy_values():
    d = {}
    update_not_none(d, zero=0, empty="", flag=False, skipped=None)
    assert d == {"zero": 0, "empty": "", "flag": False}


def test_update_not_none_invalid_mapping():
    with pytest.raises(AttributeError):
        update_not_none(None, a=1)
