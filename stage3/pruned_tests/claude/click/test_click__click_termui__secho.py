import io
import pytest
from click.termui import secho


def test_plain_message_with_newline():
    f = io.StringIO()
    secho("hello", file=f)
    assert f.getvalue() == "hello\n"


def test_no_newline():
    f = io.StringIO()
    secho("hello", file=f, nl=False)
    assert f.getvalue() == "hello"


def test_style_applied_with_color_true():
    f = io.StringIO()
    secho("hi", file=f, fg="red", color=True)
    out = f.getvalue()
    assert "\x1b[31m" in out
    assert "hi" in out
    assert out.endswith("\x1b[0m\n")


def test_style_stripped_with_color_false():
    f = io.StringIO()
    secho("hi", file=f, fg="red", color=False)
    assert f.getvalue() == "hi\n"


def test_bold_style():
    f = io.StringIO()
    secho("b", file=f, bold=True, color=True)
    assert "\x1b[1m" in f.getvalue()


def test_bg_style():
    f = io.StringIO()
    secho("b", file=f, bg="blue", color=True)
    assert "\x1b[44m" in f.getvalue()


def test_none_message_prints_newline():
    f = io.StringIO()
    secho(None, file=f)
    assert f.getvalue() == "\n"


def test_none_message_no_newline_prints_nothing():
    f = io.StringIO()
    secho(None, file=f, nl=False)
    assert f.getvalue() == ""


def test_non_string_converted():
    f = io.StringIO()
    secho(123, file=f)
    assert f.getvalue() == "123\n"


def test_bytes_written_without_style():
    f = io.BytesIO()
    secho(b"raw", file=f, fg="red", color=True)
    assert f.getvalue() == b"raw\n"


def test_bytearray_written_without_style():
    f = io.BytesIO()
    secho(bytearray(b"raw"), file=f, fg="red", color=True)
    assert f.getvalue() == b"raw\n"


def test_writes_to_stderr(capsys):
    secho("oops", err=True, color=False)
    captured = capsys.readouterr()
    assert "oops" in captured.err
    assert captured.out == ""


def test_writes_to_stdout_default(capsys):
    secho("ok", color=False)
    captured = capsys.readouterr()
    assert captured.out == "ok\n"


def test_returns_none():
    f = io.StringIO()
    assert secho("x", file=f) is None


def test_invalid_color_name_raises():
    f = io.StringIO()
    with pytest.raises(TypeError):
        secho("x", file=f, fg="not-a-color")


def test_unknown_style_kwarg_raises():
    f = io.StringIO()
    with pytest.raises(TypeError):
        secho("x", file=f, sparkly=True)
