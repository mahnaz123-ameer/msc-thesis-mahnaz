import os
import sys
import pytest
import click.utils
from click.utils import get_app_dir


@pytest.fixture
def home(monkeypatch, tmp_path):
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("USERPROFILE", str(tmp_path))
    return str(tmp_path)


def test_returns_string(home):
    assert isinstance(get_app_dir("Foo Bar"), str)


def test_force_posix(home, monkeypatch):
    monkeypatch.setattr(click.utils, "WIN", False)
    assert get_app_dir("Foo Bar", force_posix=True) == os.path.join(home, ".foo-bar")


def test_darwin(home, monkeypatch):
    monkeypatch.setattr(click.utils, "WIN", False)
    monkeypatch.setattr(sys, "platform", "darwin")
    assert get_app_dir("Foo Bar") == os.path.join(
        home, "Library", "Application Support", "Foo Bar"
    )


def test_linux_default_config(home, monkeypatch):
    monkeypatch.setattr(click.utils, "WIN", False)
    monkeypatch.setattr(sys, "platform", "linux")
    monkeypatch.delenv("XDG_CONFIG_HOME", raising=False)
    assert get_app_dir("Foo Bar") == os.path.join(home, ".config", "foo-bar")


def test_linux_xdg_config_home(home, monkeypatch):
    monkeypatch.setattr(click.utils, "WIN", False)
    monkeypatch.setattr(sys, "platform", "linux")
    monkeypatch.setenv("XDG_CONFIG_HOME", "/custom/xdg")
    assert get_app_dir("Foo Bar") == os.path.join("/custom/xdg", "foo-bar")


def test_windows_roaming(home, monkeypatch):
    monkeypatch.setattr(click.utils, "WIN", True)
    monkeypatch.setenv("APPDATA", "/appdata/roaming")
    assert get_app_dir("Foo Bar") == os.path.join("/appdata/roaming", "Foo Bar")


def test_windows_not_roaming(home, monkeypatch):
    monkeypatch.setattr(click.utils, "WIN", True)
    monkeypatch.setenv("LOCALAPPDATA", "/appdata/local")
    assert get_app_dir("Foo Bar", roaming=False) == os.path.join(
        "/appdata/local", "Foo Bar"
    )


def test_windows_missing_env_falls_back_to_home(home, monkeypatch):
    monkeypatch.setattr(click.utils, "WIN", True)
    monkeypatch.delenv("APPDATA", raising=False)
    assert get_app_dir("App") == os.path.join(os.path.expanduser("~"), "App")


def test_roaming_ignored_on_posix(home, monkeypatch):
    monkeypatch.setattr(click.utils, "WIN", False)
    monkeypatch.setattr(sys, "platform", "linux")
    monkeypatch.delenv("XDG_CONFIG_HOME", raising=False)
    assert get_app_dir("X", roaming=True) == get_app_dir("X", roaming=False)


def test_force_posix_lowercases_and_dashes(home, monkeypatch):
    monkeypatch.setattr(click.utils, "WIN", False)
    result = get_app_dir("My Cool App", force_posix=True)
    assert os.path.basename(result) == ".my-cool-app"


def test_empty_app_name_posix(home, monkeypatch):
    monkeypatch.setattr(click.utils, "WIN", False)
    monkeypatch.setattr(sys, "platform", "linux")
    monkeypatch.setenv("XDG_CONFIG_HOME", "/xdg")
    assert get_app_dir("") == os.path.join("/xdg", "")


def test_none_app_name_raises(home, monkeypatch):
    monkeypatch.setattr(click.utils, "WIN", False)
    monkeypatch.setattr(sys, "platform", "darwin")
    with pytest.raises(TypeError):
        get_app_dir(None)


def test_does_not_create_directory(home, monkeypatch):
    monkeypatch.setattr(click.utils, "WIN", False)
    path = get_app_dir("NeverCreated", force_posix=True)
    assert not os.path.exists(path)
