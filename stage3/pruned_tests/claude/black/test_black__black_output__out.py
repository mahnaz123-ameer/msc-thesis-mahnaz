import pytest

from black.output import out


def test_writes_message_to_stdout(capsys):
    out("hello")
    captured = capsys.readouterr()
    assert captured.out == "hello\n"
    assert captured.err == ""


def test_no_newline(capsys):
    out("hello", nl=False)
    assert capsys.readouterr().out == "hello"


def test_none_message_prints_newline(capsys):
    out()
    assert capsys.readouterr().out == "\n"


def test_none_message_no_newline_prints_nothing(capsys):
    out(None, nl=False)
    assert capsys.readouterr().out == ""


def test_empty_string(capsys):
    out("")
    assert capsys.readouterr().out == "\n"


def test_styles_accepted(capsys):
    out("styled", fg="green", bold=True)
    assert "styled" in capsys.readouterr().out


def test_unicode_message(capsys):
    out("héllo ✓")
    assert "héllo ✓" in capsys.readouterr().out


def test_multiline_message(capsys):
    out("a\nb")
    assert capsys.readouterr().out == "a\nb\n"


def test_returns_none(capsys):
    assert out("x") is None


def test_invalid_style_raises(capsys):
    with pytest.raises(TypeError):
        out("x", not_a_style=True)


def test_invalid_color_raises(capsys):
    with pytest.raises((TypeError, ValueError)):
        out("x", fg="not-a-color")
