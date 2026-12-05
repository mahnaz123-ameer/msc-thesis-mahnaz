import pytest

from flask.helpers import get_load_dotenv


def test_unset_returns_default_true(monkeypatch):
    monkeypatch.delenv("FLASK_SKIP_DOTENV", raising=False)
    assert get_load_dotenv() is True


def test_unset_returns_custom_default_false(monkeypatch):
    monkeypatch.delenv("FLASK_SKIP_DOTENV", raising=False)
    assert get_load_dotenv(False) is False


def test_empty_string_returns_default(monkeypatch):
    monkeypatch.setenv("FLASK_SKIP_DOTENV", "")
    assert get_load_dotenv() is True
    assert get_load_dotenv(default=False) is False


@pytest.mark.parametrize("value", ["1", "true", "True", "yes", "on", "skip"])
def test_skip_values_return_false(monkeypatch, value):
    monkeypatch.setenv("FLASK_SKIP_DOTENV", value)
    assert get_load_dotenv() is False


@pytest.mark.parametrize("value", ["0", "false", "FALSE", "False", "no", "NO"])
def test_non_skip_values_return_true(monkeypatch, value):
    monkeypatch.setenv("FLASK_SKIP_DOTENV", value)
    assert get_load_dotenv() is True


def test_set_value_ignores_default(monkeypatch):
    monkeypatch.setenv("FLASK_SKIP_DOTENV", "0")
    assert get_load_dotenv(default=False) is True
    monkeypatch.setenv("FLASK_SKIP_DOTENV", "1")
    assert get_load_dotenv(default=True) is False


def test_whitespace_padded_zero_is_treated_as_skip(monkeypatch):
    monkeypatch.setenv("FLASK_SKIP_DOTENV", " 0 ")
    assert get_load_dotenv() is False


def test_default_returned_unchanged_when_unset(monkeypatch):
    monkeypatch.delenv("FLASK_SKIP_DOTENV", raising=False)
    sentinel = object()
    assert get_load_dotenv(sentinel) is sentinel


def test_reads_env_at_call_time(monkeypatch):
    monkeypatch.setenv("FLASK_SKIP_DOTENV", "1")
    assert get_load_dotenv() is False
    monkeypatch.delenv("FLASK_SKIP_DOTENV")
    assert get_load_dotenv() is True


def test_too_many_arguments_raises_type_error():
    with pytest.raises(TypeError):
        get_load_dotenv(True, False)
