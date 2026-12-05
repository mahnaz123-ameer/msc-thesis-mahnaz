from types import SimpleNamespace
from unittest.mock import patch
from click.globals import resolve_color_default


def test_resolve_color_default_explicit_values():
    assert resolve_color_default(True) is True
    assert resolve_color_default(False) is False


def test_resolve_color_default_from_context():
    with patch("click.globals.get_current_context", return_value=SimpleNamespace(color=True)):
        assert resolve_color_default(None) is True
    with patch("click.globals.get_current_context", return_value=SimpleNamespace(color=False)):
        assert resolve_color_default(None) is False


def test_resolve_color_default_no_context():
    with patch("click.globals.get_current_context", return_value=None):
        assert resolve_color_default(None) is None
