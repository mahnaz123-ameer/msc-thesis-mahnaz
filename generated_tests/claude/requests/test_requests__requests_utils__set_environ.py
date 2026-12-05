import os

import pytest
from requests.utils import set_environ

VAR = "REQUESTS_TEST_SET_ENVIRON_VAR"


@pytest.fixture(autouse=True)
def clean_env(monkeypatch):
    monkeypatch.delenv(VAR, raising=False)
    yield


def test_sets_value_inside_context():
    with set_environ(VAR, "value"):
        assert os.environ[VAR] == "value"


def test_removes_variable_after_if_not_previously_set():
    with set_environ(VAR, "value"):
        pass
    assert VAR not in os.environ


def test_restores_previous_value(monkeypatch):
    monkeypatch.setenv(VAR, "old")
    with set_environ(VAR, "new"):
        assert os.environ[VAR] == "new"
    assert os.environ[VAR] == "old"


def test_none_value_does_nothing(monkeypatch):
    monkeypatch.setenv(VAR, "old")
    with set_environ(VAR, None):
        assert os.environ[VAR] == "old"
    assert os.environ[VAR] == "old"


def test_none_value_with_unset_variable():
    with set_environ(VAR, None):
        assert VAR not in os.environ
    assert VAR not in os.environ


def test_empty_string_value(monkeypatch):
    monkeypatch.setenv(VAR, "old")
    with set_environ(VAR, ""):
        assert os.environ[VAR] == ""
    assert os.environ[VAR] == "old"


def test_restores_on_exception(monkeypatch):
    monkeypatch.setenv(VAR, "old")
    with pytest.raises(RuntimeError):
        with set_environ(VAR, "new"):
            raise RuntimeError("boom")
    assert os.environ[VAR] == "old"


def test_removes_on_exception_when_unset():
    with pytest.raises(ValueError):
        with set_environ(VAR, "new"):
            raise ValueError
    assert VAR not in os.environ


def test_yields_none():
    with set_environ(VAR, "x") as result:
        assert result is None


def test_nested_contexts(monkeypatch):
    monkeypatch.setenv(VAR, "outer0")
    with set_environ(VAR, "a"):
        with set_environ(VAR, "b"):
            assert os.environ[VAR] == "b"
        assert os.environ[VAR] == "a"
    assert os.environ[VAR] == "outer0"


def test_non_string_value_raises():
    with pytest.raises(TypeError):
        with set_environ(VAR, 123):
            pass
