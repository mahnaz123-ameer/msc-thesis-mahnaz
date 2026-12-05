import pytest
from blib2to3.pgen2.literals import test


def test_literals_test_runs_without_error(capsys):
    test()
    captured = capsys.readouterr()
    assert captured.err == ""


def test_literals_test_reports_mismatch_if_eval_fails(monkeypatch, capsys):
    monkeypatch.setattr("blib2to3.pgen2.literals.evalString", lambda s: "WRONG")
    test()
    captured = capsys.readouterr()
    assert "WRONG" in captured.out
