import warnings

import pytest

from pydantic.plugin._loader import get_plugins
import pydantic.plugin._loader as loader


class FakeEntryPoint:
    def __init__(self, name, value, obj=None, exc=None):
        self.name = name
        self.value = value
        self._obj = obj
        self._exc = exc

    def load(self):
        if self._exc is not None:
            raise self._exc
        return self._obj


@pytest.fixture
def fake_env(monkeypatch):
    monkeypatch.setattr(loader, "_plugins", None)
    monkeypatch.setattr(loader, "_loading_plugins", False)
    monkeypatch.delenv("PYDANTIC_DISABLE_PLUGINS", raising=False)

    def install(eps):
        monkeypatch.setattr(loader, "entry_points", lambda group=None: list(eps))

    return install


def test_no_entry_points_returns_empty(fake_env):
    fake_env([])
    assert list(get_plugins()) == []


def test_loads_plugins(fake_env):
    p1, p2 = object(), object()
    fake_env([FakeEntryPoint("a", "mod:a", p1), FakeEntryPoint("b", "mod:b", p2)])
    assert list(get_plugins()) == [p1, p2]


def test_duplicate_values_loaded_once(fake_env):
    p1 = object()
    fake_env([FakeEntryPoint("a", "mod:a", p1), FakeEntryPoint("a2", "mod:a", object())])
    assert list(get_plugins()) == [p1]


def test_results_are_cached(fake_env, monkeypatch):
    p1 = object()
    fake_env([FakeEntryPoint("a", "mod:a", p1)])
    first = list(get_plugins())
    fake_env([FakeEntryPoint("b", "mod:b", object())])
    assert list(get_plugins()) == first


@pytest.mark.parametrize("value", ["__all__", "1", "true"])
def test_disable_all_plugins(fake_env, monkeypatch, value):
    fake_env([FakeEntryPoint("a", "mod:a", object())])
    monkeypatch.setenv("PYDANTIC_DISABLE_PLUGINS", value)
    assert tuple(get_plugins()) == ()


def test_disable_specific_plugins(fake_env, monkeypatch):
    p_keep = object()
    fake_env(
        [
            FakeEntryPoint("a", "mod:a", object()),
            FakeEntryPoint("b", "mod:b", p_keep),
            FakeEntryPoint("c", "mod:c", object()),
        ]
    )
    monkeypatch.setenv("PYDANTIC_DISABLE_PLUGINS", "a,c")
    assert list(get_plugins()) == [p_keep]


def test_disable_value_false_does_not_disable(fake_env, monkeypatch):
    p = object()
    fake_env([FakeEntryPoint("a", "mod:a", p)])
    monkeypatch.setenv("PYDANTIC_DISABLE_PLUGINS", "false")
    assert list(get_plugins()) == [p]


def test_import_error_warns_and_skips(fake_env):
    p = object()
    fake_env([FakeEntryPoint("bad", "mod:bad", exc=ImportError("nope")), FakeEntryPoint("ok", "mod:ok", p)])
    with pytest.warns(UserWarning, match="ImportError while loading the `bad` Pydantic plugin"):
        result = list(get_plugins())
    assert result == [p]


def test_attribute_error_warns(fake_env):
    fake_env([FakeEntryPoint("bad", "mod:bad", exc=AttributeError("x"))])
    with pytest.warns(UserWarning, match="AttributeError"):
        assert list(get_plugins()) == []


def test_other_exception_propagates(fake_env):
    fake_env([FakeEntryPoint("bad", "mod:bad", exc=RuntimeError("boom"))])
    with pytest.raises(RuntimeError):
        get_plugins()


def test_loading_flag_reset_after_exception(fake_env):
    fake_env([FakeEntryPoint("bad", "mod:bad", exc=RuntimeError("boom"))])
    with pytest.raises(RuntimeError):
        get_plugins()
    assert loader._loading_plugins is False


def test_returns_empty_while_loading(fake_env, monkeypatch):
    fake_env([FakeEntryPoint("a", "mod:a", object())])
    monkeypatch.setattr(loader, "_loading_plugins", True)
    assert tuple(get_plugins()) == ()


def test_recursive_call_during_load_returns_empty(fake_env):
    inner = []

    class EP(FakeEntryPoint):
        def load(self):
            inner.append(tuple(get_plugins()))
            return "plugin"

    fake_env([EP("a", "mod:a")])
    assert list(get_plugins()) == ["plugin"]
    assert inner == [()]
