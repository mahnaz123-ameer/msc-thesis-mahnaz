import pytest

from blib2to3.pgen2.literals import test


def test_test_returns_none():
    assert test() is None


def test_test_prints_nothing(capsys):
    test()
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == ""


def test_test_is_idempotent(capsys):
    test()
    test()
    assert capsys.readouterr().out == ""


def test_test_takes_no_arguments():
    with pytest.raises(TypeError):
        test(1)


def test_test_prints_on_mismatch(monkeypatch, capsys):
    import blib2to3.pgen2.literals as lit

    monkeypatch.setattr(lit, "evalString", lambda s: "X")
    lit.test()
    out = capsys.readouterr().out
    assert out != ""
    assert len(out.strip().splitlines()) >= 255
