import io
from unittest.mock import patch
import pytest

from click.utils import echo


def test_echo_str_and_newline_behavior():
    buf = io.StringIO()
    echo("hello", file=buf)
    assert buf.getvalue() == "hello\n"

    buf_no_nl = io.StringIO()
    echo("hello", file=buf_no_nl, nl=False)
    assert buf_no_nl.getvalue() == "hello"


def test_echo_none_and_non_str_objects():
    buf = io.StringIO()
    echo(None, file=buf)
    assert buf.getvalue() == "\n"

    num_buf = io.StringIO()
    echo(123, file=num_buf, nl=False)
    assert num_buf.getvalue() == "123"


def test_echo_bytes_to_binary_buffer_and_bytearray():
    raw = io.BytesIO()
    wrapper = io.TextIOWrapper(raw, encoding="utf-8")

    echo(b"raw-bytes", file=wrapper, nl=False)
    assert raw.getvalue() == b"raw-bytes"

    ba = bytearray(b"abc")
    echo(ba, file=wrapper, nl=True)
    assert raw.getvalue() == b"raw-bytesabc\n"


def test_echo_err_flag_and_missing_default_stream():
    out_buf = io.StringIO()
    err_buf = io.StringIO()

    with (
        patch("click.utils._default_text_stdout", return_value=out_buf),
        patch("click.utils._default_text_stderr", return_value=err_buf),
    ):
        echo("to stderr", err=True)
        assert err_buf.getvalue() == "to stderr\n"
        assert out_buf.getvalue() == ""

        echo("to stdout", err=False)
        assert out_buf.getvalue() == "to stdout\n"

    with patch("click.utils._default_text_stdout", return_value=None):
        assert echo("ignored", err=False) is None


def test_echo_empty_output_flushes_and_color_stripping():
    flushed = False

    class FlushOnly:
        def flush(self) -> None:
            nonlocal flushed
            flushed = True

    echo(None, file=FlushOnly(), nl=False)
    assert flushed is True

    ansi_buf = io.StringIO()
    with patch("click.utils.should_strip_ansi", return_value=True):
        echo("\x1b[31mred\x1b[0m", file=ansi_buf, nl=False)
    assert ansi_buf.getvalue() == "red"


def test_echo_invalid_inputs_raise_expected_exceptions():
    class BrokenWrite:
        def write(self, _data):
            raise OSError("write failed")

        def flush(self) -> None:
            pass

    with pytest.raises(OSError, match="write failed"):
        echo("msg", file=BrokenWrite())  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        echo("msg", file=object())  # type: ignore[arg-type]
