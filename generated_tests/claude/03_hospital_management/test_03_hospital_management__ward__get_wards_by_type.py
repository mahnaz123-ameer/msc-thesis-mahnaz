import pytest
from ward import get_wards_by_type


def _wards():
    return {
        "W1": {"type": "ICU"},
        "W2": {"type": "General"},
        "W3": {"type": "icu"},
        "W4": {"type": "Maternity"},
    }


def test_matches_type():
    assert set(get_wards_by_type(_wards(), "General")) == {"W2"}


def test_case_insensitive():
    assert set(get_wards_by_type(_wards(), "ICU")) == {"W1", "W3"}
    assert set(get_wards_by_type(_wards(), "iCu")) == {"W1", "W3"}


def test_no_match():
    assert get_wards_by_type(_wards(), "Surgery") == {}


def test_partial_not_matched():
    assert get_wards_by_type(_wards(), "Gen") == {}


def test_whitespace_not_stripped():
    assert get_wards_by_type(_wards(), " ICU") == {}


def test_empty_wards():
    assert get_wards_by_type({}, "ICU") == {}


def test_empty_type_matches_empty():
    assert set(get_wards_by_type({"W1": {"type": ""}, "W2": {"type": "ICU"}}, "")) == {"W1"}


def test_returns_same_objects():
    wards = _wards()
    assert get_wards_by_type(wards, "maternity")["W4"] is wards["W4"]


def test_none_type_raises():
    with pytest.raises(AttributeError):
        get_wards_by_type(_wards(), None)


def test_missing_type_key_raises():
    with pytest.raises(KeyError):
        get_wards_by_type({"W1": {"name": "x"}}, "ICU")


def test_none_wards_raises():
    with pytest.raises(AttributeError):
        get_wards_by_type(None, "ICU")
