import os

import pytest

from flask.cli import load_dotenv

dotenv = pytest.importorskip("dotenv")


@pytest.fixture
def clean_env(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    for key in ("FOO", "BAR", "BAZ", "SPAM", "EMPTY", "UNI"):
        monkeypatch.delenv(key, raising=False)
    original = dict(os.environ)
    yield tmp_path
    os.environ.clear()
    os.environ.update(original)


def test_no_files_returns_false(clean_env):
    assert load_dotenv() is False


def test_loads_dot_env(clean_env):
    (clean_env / ".env").write_text("FOO=env\n")
    assert load_dotenv() is True
    assert os.environ["FOO"] == "env"


def test_loads_flaskenv(clean_env):
    (clean_env / ".flaskenv").write_text("BAR=flask\n")
    assert load_dotenv() is True
    assert os.environ["BAR"] == "flask"


def test_env_overrides_flaskenv(clean_env):
    (clean_env / ".flaskenv").write_text("FOO=flaskenv\n")
    (clean_env / ".env").write_text("FOO=env\n")
    load_dotenv()
    assert os.environ["FOO"] == "env"


def test_explicit_path_overrides_defaults(clean_env):
    (clean_env / ".env").write_text("FOO=env\n")
    custom = clean_env / "custom.env"
    custom.write_text("FOO=custom\nBAZ=1\n")
    assert load_dotenv(custom) is True
    assert os.environ["FOO"] == "custom"
    assert os.environ["BAZ"] == "1"


def test_explicit_path_as_str(clean_env):
    custom = clean_env / "x.env"
    custom.write_text("SPAM=eggs\n")
    assert load_dotenv(str(custom)) is True
    assert os.environ["SPAM"] == "eggs"


def test_existing_env_not_overridden(clean_env, monkeypatch):
    monkeypatch.setenv("FOO", "existing")
    (clean_env / ".env").write_text("FOO=new\n")
    assert load_dotenv() is True
    assert os.environ["FOO"] == "existing"


def test_load_defaults_false_ignores_default_files(clean_env):
    (clean_env / ".env").write_text("FOO=env\n")
    assert load_dotenv(load_defaults=False) is False
    assert "FOO" not in os.environ


def test_load_defaults_false_with_path(clean_env):
    (clean_env / ".env").write_text("FOO=env\n")
    custom = clean_env / "c.env"
    custom.write_text("BAR=c\n")
    assert load_dotenv(custom, load_defaults=False) is True
    assert os.environ["BAR"] == "c"
    assert "FOO" not in os.environ


def test_nonexistent_path_returns_false(clean_env):
    assert load_dotenv(clean_env / "missing.env", load_defaults=False) is False


def test_directory_path_ignored(clean_env):
    d = clean_env / "dir"
    d.mkdir()
    assert load_dotenv(d, load_defaults=False) is False


def test_key_without_value_not_set(clean_env):
    (clean_env / ".env").write_text("EMPTY\n")
    result = load_dotenv()
    assert result is True
    assert "EMPTY" not in os.environ


def test_empty_file_returns_false(clean_env):
    (clean_env / ".env").write_text("")
    assert load_dotenv() is False


def test_utf8_values(clean_env):
    (clean_env / ".env").write_text("UNI=héllo\n", encoding="utf-8")
    load_dotenv()
    assert os.environ["UNI"] == "héllo"


def test_found_in_parent_directory(clean_env, monkeypatch):
    (clean_env / ".env").write_text("FOO=parent\n")
    sub = clean_env / "sub"
    sub.mkdir()
    monkeypatch.chdir(sub)
    assert load_dotenv() is True
    assert os.environ["FOO"] == "parent"
