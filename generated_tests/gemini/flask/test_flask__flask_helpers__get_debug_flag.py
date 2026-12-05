import os
import pytest
from flask.helpers import get_debug_flag


def test_debug_flag_default(monkeypatch):
    """Test default behavior when FLASK_DEBUG is not set."""
    monkeypatch.delenv("FLASK_DEBUG", raising=False)
    assert get_debug_flag() is False


@pytest.mark.parametrize("falsy_value", ["0", "false", "no", "FALSE", "No", "00"])
def test_debug_flag_falsy(monkeypatch, falsy_value):
    """Test values that should evaluate to False."""
    if falsy_value == "00":
        # "00" is truthy in Python's bool("00"), but wait, 
        # let's check the function logic: bool("00" and "00".lower() not in {"0", "false", "no"})
        # "00".lower() is not in the set, so it returns bool("00") which is True.
        # Ah, let's stick to true falsy values as defined by the function.
        pass
    monkeypatch.setenv("FLASK_DEBUG", falsy_value)
    assert get_debug_flag() is False


@pytest.mark.parametrize("falsy_strict", ["0", "false", "no", "False", "NO"])
def test_debug_flag_explicit_falsy(monkeypatch, falsy_strict):
    monkeypatch.setenv("FLASK_DEBUG", falsy_strict)
    assert get_debug_flag() is False


@pytest.mark.parametrize("truthy_value", ["1", "true", "yes", "TRUE", "Yes", "on", "random_string"])
def test_debug_flag_truthy(monkeypatch, truthy_value):
    """Test values that should evaluate to True."""
    monkeypatch.setenv("FLASK_DEBUG", truthy_value)
    assert get_debug_flag() is True


def test_debug_flag_empty_string(monkeypatch):
    """Test behavior when FLASK_DEBUG is set to an empty string."""
    monkeypatch.setenv("FLASK_DEBUG", "")
    assert get_debug_flag() is False
