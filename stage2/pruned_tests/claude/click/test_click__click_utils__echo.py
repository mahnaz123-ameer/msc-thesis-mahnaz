import io
import sys

import pytest

from click.utils import echo


def test_echo_string_to_stringio():
    buf = io.StringIO()
    echo("hello", file=buf)
    assert buf.getvalue() == "hello\n"


def test_echo_no_newline():
    buf = io.StringIO()
    echo("hello", file=buf, nl=False)
    assert buf.getvalue() == "hello"


def test_echo_none_message_prints_newline():
    buf = io.StringIO()
    echo(file=buf)
    assert buf.getvalue() == "\n"


def test_echo_none_no_newline_writes_nothing():
    buf = io.StringIO()
    echo(None, file=buf, nl=False)
    assert buf.getvalue() == ""


def test_echo_empty_string_no_newline():
    buf = io.StringIO()
    echo("", file=buf, nl=False)
    assert buf.getvalue() == ""


def test_echo_non_string_converted():
    buf = io.StringIO()
    echo(123, file=buf)
    echo([1, 2], file=buf)
    assert buf.getvalue() == "123\n[1, 2]\n"


def test_echo_bytes_to_binary_stream():
    buf = io.BytesIO()
    echo(b"data", file=buf)
    assert buf.getvalue() == b"data\n"


def test_echo_bytearray_to_binary_stream():
    buf = io.BytesIO()
    echo(bytearray(b"abc"), file=buf, nl=False)
    assert buf.getvalue() == b"abc"


def test_echo_bytes_to_text_wrapper_writes_to_buffer():
    raw = io.BytesIO()
    wrapper = io.TextIOWrapper(raw, encoding="utf-8")
    echo(b"bin", file=wrapper)
    wrapper.flush()
    assert raw.getvalue() == b"bin\n"


def test_echo_strips_ansi_for_non_tty():
    buf = io.StringIO()
    echo("\033[31mred\033[0m", file=buf)
    assert buf.getvalue() == "red\n"


def test_echo_color_true_keeps_ansi():
    buf = io.StringIO()
    echo("\033[31mred\033[0m", file=buf, color=True)
    assert buf.getvalue() == "\033[31mred\033[0m\n"


def test_echo_color_false_strips_ansi():
    buf = io.StringIO()
    echo("\033[1mbold\033[0m", file=buf, color=False)
    assert buf.getvalue() == "bold\n"


def test_echo_to_stdout(capsys):
    echo("out")
    captured = capsys.readouterr()
    assert captured.out == "out\n"
    assert captured.err == ""


def test_echo_err_to_stderr(capsys):
    echo("oops", err=True)
    captured = capsys.readouterr()
    assert captured.err == "oops\n"
    assert captured.out == ""


def test_echo_unicode():
    buf = io.StringIO()
    echo("héllo ✓", file=buf)
    assert buf.getvalue() == "héllo ✓\n"


def test_echo_flushes_file():
    class Tracking(io.StringIO):
        flushed = 0

        def flush(self):
            self.flushed += 1
            super().flush()

    buf = Tracking()
    echo("x", file=buf)
    assert buf.flushed >= 1


def test_echo_empty_flushes_without_write():
    class Tracking(io.StringIO):
        flushed = 0

        def flush(self):
            self.flushed += 1

    buf = Tracking()
    echo("", file=buf, nl=False)
    assert buf.flushed == 1
    assert buf.getvalue() == ""


def test_echo_no_stdout_returns_silently(monkeypatch):
    monkeypatch.setattr(sys, "stdout", None)
    echo("nothing")


def test_echo_invalid_file_raises():
    with pytest.raises(AttributeError):
        echo("x", file=object())
