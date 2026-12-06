import pytest
from ward import get_wards_by_type


def test_get_wards_by_type_exact_match():
    wards = {
        "W1": {"type": "ICU", "total_beds": 10},
        "W2": {"type": "General", "total_beds": 20},
        "W3": {"type": "ICU", "total_beds": 8},
    }
    result = get_wards_by_type(wards, "ICU")
    assert set(result.keys()) == {"W1", "W3"}
    assert result["W1"]["total_beds"] == 10
    assert result["W3"]["total_beds"] == 8


def test_get_wards_by_type_case_insensitive():
    wards = {
        "W1": {"type": "ICU"},
        "W2": {"type": "icu"},
        "W3": {"type": "Icu"},
        "W4": {"type": "Pediatric"},
    }
    result = get_wards_by_type(wards, "iCu")
    assert set(result.keys()) == {"W1", "W2", "W3"}


def test_get_wards_by_type_no_match():
    wards = {
        "W1": {"type": "ICU"},
        "W2": {"type": "General"},
    }
    assert get_wards_by_type(wards, "Maternity") == {}


def test_get_wards_by_type_empty_wards():
    assert get_wards_by_type({}, "ICU") == {}


def test_get_wards_by_type_empty_string():
    wards = {
        "W1": {"type": "ICU"},
        "W2": {"type": ""},
    }
    assert get_wards_by_type(wards, "") == {"W2": {"type": ""}}


def test_get_wards_by_type_returns_new_dict():
    wards = {"W1": {"type": "ICU"}}
    result = get_wards_by_type(wards, "ICU")
    assert result is not wards
    result["W2"] = {"type": "ICU"}
    assert "W2" not in wards


def test_get_wards_by_type_invalid_inputs():
    with pytest.raises(AttributeError):
        get_wards_by_type(None, "ICU")

    wards = {"W1": {"type": "ICU"}}
    with pytest.raises(AttributeError):
        get_wards_by_type(wards, None)
    with pytest.raises(AttributeError):
        get_wards_by_type(wards, 123)

    with pytest.raises(KeyError):
        get_wards_by_type({"W1": {}}, "ICU")

    with pytest.raises(AttributeError):
        get_wards_by_type({"W1": {"type": None}}, "ICU")
