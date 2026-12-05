import sys, types
import pytest
from flask import Flask
from flask.cli import locate_app, NoAppException

def install(monkeypatch, name, **attrs):
    module=types.ModuleType(name)
    for key,value in attrs.items(): setattr(module,key,value)
    monkeypatch.setitem(sys.modules,name,module)
    return module
def test_locates_single_app(monkeypatch):
    app=Flask("one"); install(monkeypatch,"test_app_one",app=app); assert locate_app("test_app_one",None) is app
def test_locates_explicit_app_name(monkeypatch):
    app=Flask("two"); install(monkeypatch,"test_app_two",web=app); assert locate_app("test_app_two","web") is app
def test_locates_create_app_factory(monkeypatch):
    app=Flask("factory"); install(monkeypatch,"test_app_factory",create_app=lambda:app); assert locate_app("test_app_factory",None) is app
def test_missing_module_returns_none_when_suppressed():
    assert locate_app("module_that_does_not_exist_987654",None,False) is None
def test_missing_module_raises_by_default():
    with pytest.raises(NoAppException): locate_app("module_that_does_not_exist_987654",None)
def test_unknown_explicit_app_raises(monkeypatch):
    install(monkeypatch,"test_app_unknown")
    with pytest.raises(NoAppException): locate_app("test_app_unknown","missing")
def test_multiple_apps_are_ambiguous(monkeypatch):
    install(monkeypatch,"test_app_many",a=Flask("a"),b=Flask("b"))
    with pytest.raises(NoAppException): locate_app("test_app_many",None)
def test_explicit_factory_call(monkeypatch):
    app=Flask("called"); install(monkeypatch,"test_app_called",build=lambda:app); assert locate_app("test_app_called","build()") is app
def test_explicit_non_flask_attribute_raises(monkeypatch):
    install(monkeypatch,"test_app_bad",thing=42)
    with pytest.raises(NoAppException): locate_app("test_app_bad","thing")
def test_factory_must_return_app(monkeypatch):
    install(monkeypatch,"test_app_bad_factory",create_app=lambda:42)
    with pytest.raises(NoAppException): locate_app("test_app_bad_factory",None)
