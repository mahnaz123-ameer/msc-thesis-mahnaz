import pytest
from driver import is_rating_below_threshold


def test_rating_below_threshold_true(monkeypatch):
    monkeypatch.setattr("driver.get_average_rating", lambda drivers, did: 2.5)
    drivers = {}
    assert is_rating_below_threshold(drivers, "driver_1", threshold=3.5) is True


def test_rating_below_threshold_false(monkeypatch):
    monkeypatch.setattr("driver.get_average_rating", lambda drivers, did: 4.2)
    drivers = {}
    assert is_rating_below_threshold(drivers, "driver_1", threshold=3.5) is False


def test_rating_equal_to_threshold(monkeypatch):
    monkeypatch.setattr("driver.get_average_rating", lambda drivers, did: 3.5)
    drivers = {}
    assert is_rating_below_threshold(drivers, "driver_1", threshold=3.5) is False


def test_rating_none_returns_false(monkeypatch):
    monkeypatch.setattr("driver.get_average_rating", lambda drivers, did: None)
    drivers = {}
    assert is_rating_below_threshold(drivers, "non_existent", threshold=3.5) is False


def test_default_threshold(monkeypatch):
    monkeypatch.setattr("driver.get_average_rating", lambda drivers, did: 3.0)
    drivers = {}
    # Default threshold is 3.5, so 3.0 should be below it
    assert is_rating_below_threshold(drivers, "driver_1") is True


def test_custom_threshold_edge_case(monkeypatch):
    monkeypatch.setattr("driver.get_average_rating", lambda drivers, did: 4.0)
    drivers = {}
    assert is_rating_below_threshold(drivers, "driver_1", threshold=4.5) is True
    assert is_rating_below_threshold(drivers, "driver_1", threshold=4.0) is False
