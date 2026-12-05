import types
import pytest
import pydantic.plugin._loader as loader_mod
from pydantic.plugin._loader import get_plugins


def test_get_plugins_disabled_all(monkeypatch):
    monkeypatch.setenv("PYDANTIC_DISABLE_PLUGINS", "__all__")
    monkeypatch.setattr(loader_mod, "_loading_plugins", False)
    assert tuple(get_plugins()) == ()


def test_get_plugins_while_loading_returns_empty(monkeypatch):
    monkeypatch.delenv("PYDANTIC_DISABLE_PLUGINS", raising=False)
    monkeypatch.setattr(loader_mod, "_loading_plugins", True)
    assert tuple(get_plugins()) == ()


def test_get_plugins_loads_and_handles_import_error(monkeypatch):
    monkeypatch.delenv("PYDANTIC_DISABLE_PLUGINS", raising=False)
    monkeypatch.setattr(loader_mod, "_plugins", None)
    monkeypatch.setattr(loader_mod, "_loading_plugins", False)

    plugin_obj = types.SimpleNamespace(name="ok_plugin")

    class FakeEP:
        def __init__(self, name, value, exc=None, res=None):
            self.name = name
            self.value = value
            self._exc = exc
            self._res = res

        def load(self):
            if self._exc:
                raise self._exc
            return self._res

    eps = [
        FakeEP("ok", "mod:ok", res=plugin_obj),
        FakeEP("bad", "mod:bad", exc=ImportError("missing")),
    ]
    monkeypatch.setattr(loader_mod, "entry_points", lambda group: eps)

    with pytest.warns(UserWarning, match="while loading the `bad` Pydantic plugin"):
        loaded = list(get_plugins())
    assert loaded == [plugin_obj]
