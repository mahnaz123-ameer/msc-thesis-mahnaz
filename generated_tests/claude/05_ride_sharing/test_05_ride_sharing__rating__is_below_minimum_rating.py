import pytest
from rating import is_below_minimum_rating


def _patch_avg(monkeypatch, value, calls=None):
    def fake_get_average_rating(ratings, user_id, user_type):
        if calls is not None:
            calls.append((ratings, user_id, user_type))
        return value

    monkeypatch.setattr("rating.get_average_rating", fake_get_average_rating)


def test_below_default_threshold_returns_true(monkeypatch):
    _patch_avg(monkeypatch, 3.0)
    assert is_below_minimum_rating({}, "U1") is True


def test_above_default_threshold_returns_false(monkeypatch):
    _patch_avg(monkeypatch, 4.8)
    assert is_below_minimum_rating({}, "U1") is False


def test_equal_to_default_threshold_returns_false(monkeypatch):
    _patch_avg(monkeypatch, 3.5)
    assert is_below_minimum_rating({}, "U1") is False


def test_just_below_threshold_returns_true(monkeypatch):
    _patch_avg(monkeypatch, 3.499)
    assert is_below_minimum_rating({}, "U1") is True


def test_custom_threshold(monkeypatch):
    _patch_avg(monkeypatch, 4.0)
    assert is_below_minimum_rating({}, "U1", threshold=4.5) is True
    assert is_below_minimum_rating({}, "U1", threshold=4.0) is False


def test_zero_rating_below_threshold(monkeypatch):
    _patch_avg(monkeypatch, 0)
    assert is_below_minimum_rating({}, "U1") is True


def test_zero_threshold_never_below_for_non_negative(monkeypatch):
    _patch_avg(monkeypatch, 0)
    assert is_below_minimum_rating({}, "U1", threshold=0) is False


def test_default_user_type_is_driver(monkeypatch):
    calls = []
    ratings = {"U1": [5]}
    _patch_avg(monkeypatch, 5.0, calls)
    is_below_minimum_rating(ratings, "U1")
    assert calls == [(ratings, "U1", "driver")]


def test_user_type_rider_is_passed_through(monkeypatch):
    calls = []
    _patch_avg(monkeypatch, 5.0, calls)
    is_below_minimum_rating({}, "R1", user_type="rider")
    assert calls[0][2] == "rider"


def test_none_average_raises_type_error(monkeypatch):
    _patch_avg(monkeypatch, None)
    with pytest.raises(TypeError):
        is_below_minimum_rating({}, "U1")


def test_string_threshold_raises_type_error(monkeypatch):
    _patch_avg(monkeypatch, 4.0)
    with pytest.raises(TypeError):
        is_below_minimum_rating({}, "U1", threshold="3.5")
