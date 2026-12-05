import pytest

from black.output import err


def test_writes_message_to_stderr(capsys):
    err("hello")
    captured = capsys.readouterr()
    assert captured.err == "hello\n"
    assert captured.out == ""


def test_no_newline(capsys):
    err("hello", nl=False)
    assert capsys.readouterr().err == "hello"


def test_none_message_prints_newline(capsys):
    err()
    assert capsys.readouterr().err == "\n"


def test_none_message_no_newline_prints_nothing(capsys):
    err(None, nl=False)
    assert capsys.readouterr().err == ""


def test_empty_string(capsys):
    err("")
    assert capsys.readouterr().err == "\n"


def test_styles_accepted(capsys):
    err("styled", fg="red", bold=True)
    output = capsys.readouterr().err
    assert "styled" in output


def test_unicode_message(capsys):
    err("héllo ✓")
    assert "héllo ✓" in capsys.readouterr().err


def test_multiline_message(capsys):
    err("a\nb")
    assert capsys.readouterr().err == "a\nb\n"


def test_returns_none(capsys):
    assert err("x") is None


def test_invalid_style_raises(capsys):
    with pytest.raises(TypeError):
        err("x", not_a_style=True)


def test_invalid_color_raises(capsys):
    with pytest.raises((TypeError, ValueError)):
        err("x", fg="not-a-color")
