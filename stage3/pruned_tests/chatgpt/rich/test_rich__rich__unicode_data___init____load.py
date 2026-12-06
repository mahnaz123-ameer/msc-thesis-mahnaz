import pytest

from rich._unicode_data import load


def test_load_default_version_returns_cell_table():
    table = load()
    assert table is not None






def test_load_latest_and_auto_return_same_table_when_environment_is_latest(monkeypatch):
    monkeypatch.setenv("UNICODE_VERSION", "latest")
    assert load("auto") is load("latest")








def test_load_invalid_version_falls_back_to_latest():
    assert load("invalid-version") is load("latest")










def test_load_environment_supported_version(monkeypatch):
    monkeypatch.setenv("UNICODE_VERSION", "15.0.0")
    assert load("auto") is load("15.0.0")


def test_load_environment_variable_defaults_to_latest(monkeypatch):
    monkeypatch.delenv("UNICODE_VERSION", raising=False)
    assert load("auto") is load("latest")


def test_load_future_version_uses_latest_available_version():
    assert load("999.0.0") is load("latest")


def test_load_older_version_uses_nearest_available_previous_version():
    table = load("1.0.0")
    assert table is not None






def test_load_auto_result_is_cached(monkeypatch):
    monkeypatch.setenv("UNICODE_VERSION", "latest")
    first = load("auto")
    monkeypatch.setenv("UNICODE_VERSION", "invalid")
    second = load("auto")
    assert first is second


def test_load_none_version_falls_back_to_latest():
    assert load(None) is load("latest")


def test_load_integer_version_falls_back_to_latest():
    assert load(15) is load("latest")


def test_load_list_version_falls_back_to_latest():
    assert load(["15", "0", "0"]) is load("latest")


def test_load_boolean_version_falls_back_to_latest():
    assert load(True) is load("latest")


def test_load_version_with_leading_or_trailing_whitespace_falls_back_to_latest():
    assert load(" 15.0.0 ") is load("latest")


def test_load_negative_version_falls_back_to_latest():
    assert load("-1.0.0") is load("latest")


def test_load_version_with_too_many_components_falls_back_to_latest():
    assert load("15.0.0.1") is load("latest")




def test_load_different_versions_can_return_cell_tables():
    first = load("latest")
    second = load("15.0.0")
    assert first is not None
    assert second is not None
