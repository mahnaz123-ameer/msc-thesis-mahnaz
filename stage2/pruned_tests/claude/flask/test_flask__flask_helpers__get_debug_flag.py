import pytest

from flask.helpers import get_debug_flag


def test_unset_returns_false(monkeypatch):
    monkeypatch.delenv("FLASK_DEBUG", raising=False)
    assert get_debug_flag() is False


def test_empty_string_returns_false(monkeypatch):
    monkeypatch.setenv("FLASK_DEBUG", "")
    assert get_debug_flag() is False


@pytest.mark.parametrize("value", ["1", "true", "True", "TRUE", "yes", "on", "2", "debug"])
def test_truthy_values(monkeypatch, value):
    monkeypatch.setenv("FLASK_DEBUG", value)
    assert get_debug_flag() is True


@pytest.mark.parametrize("value", ["0", "false", "False", "FALSE", "no", "No", "NO"])
def test_falsy_values(monkeypatch, value):
    monkeypatch.setenv("FLASK_DEBUG", value)
    assert get_debug_flag() is False


def test_off_is_treated_as_true(monkeypatch):
    # Only "0", "false" and "no" disable debug
    monkeypatch.setenv("FLASK_DEBUG", "off")
    assert get_debug_flag() is True


def test_whitespace_padded_false_is_true(monkeypatch):
    monkeypatch.setenv("FLASK_DEBUG", " false ")
    assert get_debug_flag() is True


def test_whitespace_only_is_true(monkeypatch):
    monkeypatch.setenv("FLASK_DEBUG", " ")
    assert get_debug_flag() is True


def test_reads_env_at_call_time(monkeypatch):
    monkeypatch.setenv("FLASK_DEBUG", "1")
    assert get_debug_flag() is True
    monkeypatch.setenv("FLASK_DEBUG", "0")
    assert get_debug_flag() is False


def test_returns_bool(monkeypatch):
    monkeypatch.setenv("FLASK_DEBUG", "yes")
    assert type(get_debug_flag()) is bool


def test_takes_no_arguments():
    with pytest.raises(TypeError):
        get_debug_flag(True)
