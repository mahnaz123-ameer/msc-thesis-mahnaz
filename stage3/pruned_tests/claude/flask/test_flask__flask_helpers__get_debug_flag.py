import pytest

from flask.helpers import get_debug_flag


def test_unset_returns_false(monkeypatch):
    monkeypatch.delenv("FLASK_DEBUG", raising=False)
    assert get_debug_flag() is False




@pytest.mark.parametrize("value", ["1",       ])
def test_truthy_values(monkeypatch, value):
    monkeypatch.setenv("FLASK_DEBUG", value)
    assert get_debug_flag() is True


@pytest.mark.parametrize("value", ["0", "false",   "no",  ])
def test_falsy_values(monkeypatch, value):
    monkeypatch.setenv("FLASK_DEBUG", value)
    assert get_debug_flag() is False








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
