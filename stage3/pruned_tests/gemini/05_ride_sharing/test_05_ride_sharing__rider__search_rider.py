import pytest
from rider import search_rider


def test_search_rider_normal():
    riders = {
        "U1": {"phone": "01711111111"},
        "U2": {"phone": "01822222222"},
    }
    assert search_rider(riders, "01822222222") == "U2"


def test_search_rider_not_found_and_empty():
    assert search_rider({}, "01711111111") is None
    assert search_rider({"U1": {"phone": "01711111111"}}, "01900000000") is None
    assert search_rider({"U1": {"phone": "01711111111"}}, None) is None


def test_search_rider_invalid_raises():
    with pytest.raises(AttributeError):
        search_rider(None, "01711111111")
