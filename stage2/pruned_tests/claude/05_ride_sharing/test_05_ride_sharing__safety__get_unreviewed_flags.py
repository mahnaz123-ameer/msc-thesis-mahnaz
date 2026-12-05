import pytest
from safety import get_unreviewed_flags


def make_flags():
    return {
        "r1": {"reason": "speed", "reviewed": False},
        "r2": {"reason": "route", "reviewed": True},
        "r3": {"reason": "sos", "reviewed": False},
    }


def test_returns_unreviewed():
    assert set(get_unreviewed_flags(make_flags())) == {"r1", "r3"}


def test_empty():
    assert get_unreviewed_flags({}) == {}


def test_all_reviewed():
    assert get_unreviewed_flags({"a": {"reviewed": True}}) == {}


def test_all_unreviewed():
    flags = {"a": {"reviewed": False}, "b": {"reviewed": False}}
    assert get_unreviewed_flags(flags) == flags


def test_values_same_objects():
    flags = make_flags()
    assert get_unreviewed_flags(flags)["r3"] is flags["r3"]


def test_returns_new_dict():
    flags = {"a": {"reviewed": False}}
    assert get_unreviewed_flags(flags) is not flags


def test_truthiness_of_reviewed():
    flags = {"a": {"reviewed": ""}, "b": {"reviewed": "yes"}}
    assert set(get_unreviewed_flags(flags)) == {"a"}


def test_missing_reviewed_raises():
    with pytest.raises(KeyError):
        get_unreviewed_flags({"a": {}})


def test_none_raises():
    with pytest.raises(AttributeError):
        get_unreviewed_flags(None)
