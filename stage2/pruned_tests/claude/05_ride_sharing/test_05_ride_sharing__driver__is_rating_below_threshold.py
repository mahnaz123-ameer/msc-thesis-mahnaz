import pytest
from driver import is_rating_below_threshold


def _patch_avg(monkeypatch, value, calls=None):
    def fake_get_average_rating(drivers, driver_id):
        if calls is not None:
            calls.append((drivers, driver_id))
        return value

    monkeypatch.setattr("driver.get_average_rating", fake_get_average_rating)


def test_rating_below_default_threshold_returns_true(monkeypatch):
    _patch_avg(monkeypatch, 3.0)
    assert is_rating_below_threshold({"D1": {}}, "D1") is True


def test_rating_above_default_threshold_returns_false(monkeypatch):
    _patch_avg(monkeypatch, 4.5)
    assert is_rating_below_threshold({"D1": {}}, "D1") is False


def test_rating_equal_to_default_threshold_returns_false(monkeypatch):
    _patch_avg(monkeypatch, 3.5)
    assert is_rating_below_threshold({"D1": {}}, "D1") is False


def test_rating_just_below_threshold_returns_true(monkeypatch):
    _patch_avg(monkeypatch, 3.49)
    assert is_rating_below_threshold({"D1": {}}, "D1") is True


def test_custom_threshold_higher(monkeypatch):
    _patch_avg(monkeypatch, 4.0)
    assert is_rating_below_threshold({"D1": {}}, "D1", threshold=4.5) is True


def test_custom_threshold_lower(monkeypatch):
    _patch_avg(monkeypatch, 3.0)
    assert is_rating_below_threshold({"D1": {}}, "D1", threshold=2.5) is False


def test_custom_threshold_equal(monkeypatch):
    _patch_avg(monkeypatch, 4.0)
    assert is_rating_below_threshold({"D1": {}}, "D1", threshold=4.0) is False


def test_no_rating_returns_false(monkeypatch):
    _patch_avg(monkeypatch, None)
    assert is_rating_below_threshold({"D1": {}}, "D1") is False


def test_no_rating_returns_false_even_with_high_threshold(monkeypatch):
    _patch_avg(monkeypatch, None)
    assert is_rating_below_threshold({}, "D1", threshold=100) is False


def test_zero_average_is_below_threshold(monkeypatch):
    _patch_avg(monkeypatch, 0)
    assert is_rating_below_threshold({"D1": {}}, "D1") is True


def test_zero_average_with_zero_threshold(monkeypatch):
    _patch_avg(monkeypatch, 0)
    assert is_rating_below_threshold({"D1": {}}, "D1", threshold=0) is False


def test_passes_arguments_to_get_average_rating(monkeypatch):
    calls = []
    drivers = {"D1": {"rating": [5]}}
    _patch_avg(monkeypatch, 5.0, calls)
    is_rating_below_threshold(drivers, "D1")
    assert calls == [(drivers, "D1")]


def test_non_numeric_threshold_raises_type_error(monkeypatch):
    _patch_avg(monkeypatch, 4.0)
    with pytest.raises(TypeError):
        is_rating_below_threshold({"D1": {}}, "D1", threshold="3.5")


def test_real_helper_unknown_driver_returns_false():
    assert is_rating_below_threshold({}, "UNKNOWN") is False
