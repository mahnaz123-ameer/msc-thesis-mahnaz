import importlib
import pytest
loader=importlib.import_module("pydantic.plugin._loader")
def reset(monkeypatch):
    monkeypatch.setattr(loader,"_plugins",None); monkeypatch.setattr(loader,"_loading_plugins",False)
def test_disable_all_returns_empty(monkeypatch):
    reset(monkeypatch); monkeypatch.setenv("PYDANTIC_DISABLE_PLUGINS","__all__"); assert list(loader.get_plugins())==[]
def test_disable_one_returns_empty_when_no_plugins_loaded(monkeypatch):
    reset(monkeypatch); monkeypatch.setenv("PYDANTIC_DISABLE_PLUGINS","1"); assert list(loader.get_plugins())==[]
def test_disable_true_returns_empty(monkeypatch):
    reset(monkeypatch); monkeypatch.setenv("PYDANTIC_DISABLE_PLUGINS","true"); assert list(loader.get_plugins())==[]
def test_loading_guard_returns_empty(monkeypatch):
    reset(monkeypatch); monkeypatch.delenv("PYDANTIC_DISABLE_PLUGINS",raising=False); monkeypatch.setattr(loader,"_loading_plugins",True); assert list(loader.get_plugins())==[]
def test_no_entry_points_returns_empty(monkeypatch):
    reset(monkeypatch); monkeypatch.delenv("PYDANTIC_DISABLE_PLUGINS",raising=False); monkeypatch.setattr(loader,"entry_points",lambda **kw:[]); assert list(loader.get_plugins())==[]
def test_cached_plugins_are_returned(monkeypatch):
    marker=object(); monkeypatch.setattr(loader,"_plugins",{"x":marker}); monkeypatch.setattr(loader,"_loading_plugins",False); monkeypatch.delenv("PYDANTIC_DISABLE_PLUGINS",raising=False); assert list(loader.get_plugins())==[marker]
def test_disabled_value_with_commas_is_safe(monkeypatch):
    reset(monkeypatch); monkeypatch.setenv("PYDANTIC_DISABLE_PLUGINS","one,two"); monkeypatch.setattr(loader,"entry_points",lambda **kw:[]); assert list(loader.get_plugins())==[]
def test_get_plugins_result_is_iterable(monkeypatch):
    reset(monkeypatch); monkeypatch.setenv("PYDANTIC_DISABLE_PLUGINS","__all__"); assert iter(loader.get_plugins()) is not None
def test_empty_environment_can_load(monkeypatch):
    reset(monkeypatch); monkeypatch.delenv("PYDANTIC_DISABLE_PLUGINS",raising=False); monkeypatch.setattr(loader,"entry_points",lambda **kw:[]); assert list(loader.get_plugins())==[]
def test_cached_empty_plugins_stays_empty(monkeypatch):
    monkeypatch.setattr(loader,"_plugins",{}); monkeypatch.setattr(loader,"_loading_plugins",False); monkeypatch.delenv("PYDANTIC_DISABLE_PLUGINS",raising=False); assert list(loader.get_plugins())==[]
