import pytest
from rider import search_rider


def make_riders():
    return {
        "u1": {"phone": "01700000001"},
        "u2": {"phone": "01700000002"},
    }


def test_find_existing_phone():
    assert search_rider(make_riders(), "01700000002") == "u2"


def test_find_first_rider():
    assert search_rider(make_riders(), "01700000001") == "u1"


def test_phone_not_found():
    assert search_rider(make_riders(), "0000") is None


def test_empty_riders():
    assert search_rider({}, "01700000001") is None


def test_duplicate_phone_returns_first():
    riders = {"a": {"phone": "123"}, "b": {"phone": "123"}}
    assert search_rider(riders, "123") == "a"


def test_exact_match_required():
    assert search_rider(make_riders(), "1700000001") is None
    assert search_rider(make_riders(), " 01700000001") is None


def test_type_sensitive():
    riders = {"a": {"phone": 123}}
    assert search_rider(riders, "123") is None
    assert search_rider(riders, 123) == "a"


def test_none_phone():
    riders = {"a": {"phone": None}}
    assert search_rider(riders, None) == "a"


def test_missing_phone_key_raises():
    with pytest.raises(KeyError):
        search_rider({"a": {}}, "123")


def test_none_riders_raises():
    with pytest.raises(AttributeError):
        search_rider(None, "123")
