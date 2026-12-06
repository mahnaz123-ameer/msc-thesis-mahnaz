import platform

import pytest

from rich.diagnose import report


@pytest.fixture
def wide_terminal(monkeypatch):
    monkeypatch.setenv("COLUMNS", "200")
    monkeypatch.delenv("FORCE_COLOR", raising=False)


def test_returns_none(capsys, wide_terminal):
    assert report() is None


def test_prints_something(capsys, wide_terminal):
    report()
    assert capsys.readouterr().out.strip() != ""


def test_includes_environment_variables_panel(capsys, wide_terminal):
    report()
    assert "Environment Variables" in capsys.readouterr().out


def test_includes_platform(capsys, wide_terminal):
    report()
    assert f'platform="{platform.system()}"' in capsys.readouterr().out


def test_includes_console_inspection(capsys, wide_terminal):
    report()
    assert "Console" in capsys.readouterr().out


def test_reports_env_variable_value(capsys, wide_terminal, monkeypatch):
    monkeypatch.setenv("TERM_PROGRAM", "my-test-terminal")
    report()
    assert "my-test-terminal" in capsys.readouterr().out


def test_lists_unset_env_variable_names(capsys, wide_terminal, monkeypatch):
    monkeypatch.delenv("JUPYTER_LINES", raising=False)
    report()
    out = capsys.readouterr().out
    assert "JUPYTER_LINES" in out


def test_arguments_raise_type_error():
    with pytest.raises(TypeError):
        report("unexpected")
