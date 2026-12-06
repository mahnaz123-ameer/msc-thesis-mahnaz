import pytest
from safety import get_unreviewed_flags


def test_get_unreviewed_flags_normal():
    flags = {
        "R1": {"reviewed": False},
        "R2": {"reviewed": True},
        "R3": {"reviewed": False},
    }
    res = get_unreviewed_flags(flags)
    assert set(res.keys()) == {"R1", "R3"}


def test_get_unreviewed_flags_empty_and_all_reviewed():
    assert get_unreviewed_flags({}) == {}
    assert get_unreviewed_flags({"R1": {"reviewed": True}}) == {}


def test_get_unreviewed_flags_invalid_raises():
    with pytest.raises(AttributeError):
        get_unreviewed_flags(None)
