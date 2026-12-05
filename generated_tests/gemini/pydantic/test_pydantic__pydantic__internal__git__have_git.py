import subprocess
import pytest
from pydantic._internal._git import have_git


def test_have_git_true(monkeypatch):
    monkeypatch.setattr(subprocess, "check_output", lambda cmd: b"usage: git")
    assert have_git() is True


def test_have_git_called_process_error(monkeypatch):
    def fail(cmd):
        raise subprocess.CalledProcessError(1, cmd)

    monkeypatch.setattr(subprocess, "check_output", fail)
    assert have_git() is False


def test_have_git_os_error(monkeypatch):
    def fail(cmd):
        raise FileNotFoundError("git not found")

    monkeypatch.setattr(subprocess, "check_output", fail)
    assert have_git() is False
