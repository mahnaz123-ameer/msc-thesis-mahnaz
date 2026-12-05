import io
from unittest.mock import patch
from click.termui import secho


def test_secho_styles_string_and_writes_to_file():
    buf = io.StringIO()
    secho("hello", file=buf, fg="red", bold=True, color=True)
    out = buf.getvalue()
    assert "hello" in out
    assert "\x1b[" in out


def test_secho_non_string_converted():
    buf = io.StringIO()
    secho(42, file=buf, nl=False, color=False)
    assert buf.getvalue() == "42"


def test_secho_bytes_passed_without_styling():
    buf = io.BytesIO()
    with patch("click.termui.echo") as mock_echo:
        secho(b"raw", file=buf, nl=False, err=True, color=True, fg="green")
        mock_echo.assert_called_once_with(b"raw", file=buf, nl=False, err=True, color=True)


def test_secho_none_message():
    with patch("click.termui.echo") as mock_echo:
        secho(None, nl=True, err=False, color=None, fg="blue")
        mock_echo.assert_called_once_with(None, file=None, nl=True, err=False, color=None)
