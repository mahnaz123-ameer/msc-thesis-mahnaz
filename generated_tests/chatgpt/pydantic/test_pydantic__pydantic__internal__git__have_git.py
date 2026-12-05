from pydantic._internal._git import have_git
import subprocess
import pydantic._internal._git as git_module


def test_returns_true_when_git_help_succeeds(monkeypatch):
    monkeypatch.setattr(git_module.subprocess, "check_output", lambda args: b"git help")
    assert have_git() is True


def test_returns_false_when_git_is_missing(monkeypatch):
    def missing(args): raise OSError("not found")
    monkeypatch.setattr(git_module.subprocess, "check_output", missing)
    assert have_git() is False


def test_returns_false_when_git_exits_unsuccessfully(monkeypatch):
    def failed(args): raise subprocess.CalledProcessError(1, args)
    monkeypatch.setattr(git_module.subprocess, "check_output", failed)
    assert have_git() is False


def test_passes_git_help_argument(monkeypatch):
    seen=[]
    monkeypatch.setattr(git_module.subprocess, "check_output", lambda args: seen.append(args) or b"")
    assert have_git() is True and seen == [["git", "--help"]]


def test_success_with_empty_output(monkeypatch):
    monkeypatch.setattr(git_module.subprocess, "check_output", lambda args: b"")
    assert have_git() is True


def test_success_with_text_output(monkeypatch):
    monkeypatch.setattr(git_module.subprocess, "check_output", lambda args: b"usage")
    assert have_git() is True


def test_handles_permission_oserror(monkeypatch):
    def denied(args): raise PermissionError("denied")
    monkeypatch.setattr(git_module.subprocess, "check_output", denied)
    assert have_git() is False


def test_handles_file_not_found(monkeypatch):
    def missing(args): raise FileNotFoundError("git")
    monkeypatch.setattr(git_module.subprocess, "check_output", missing)
    assert have_git() is False


def test_handles_nonzero_exit_code(monkeypatch):
    def failed(args): raise subprocess.CalledProcessError(127, args)
    monkeypatch.setattr(git_module.subprocess, "check_output", failed)
    assert have_git() is False


def test_result_is_boolean(monkeypatch):
    monkeypatch.setattr(git_module.subprocess, "check_output", lambda args: b"ok")
    assert type(have_git()) is bool
