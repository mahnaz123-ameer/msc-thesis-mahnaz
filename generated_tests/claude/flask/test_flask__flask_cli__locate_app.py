import sys
import types

import pytest
from flask import Flask
from flask.cli import NoAppException
from flask.cli import locate_app


@pytest.fixture
def make_module(monkeypatch):
    def _make(name, **attrs):
        mod = types.ModuleType(name)
        for key, value in attrs.items():
            setattr(mod, key, value)
        monkeypatch.setitem(sys.modules, name, mod)
        return mod

    return _make


def test_finds_app_attribute(make_module):
    app = Flask("a")
    make_module("fake_mod_app", app=app)
    assert locate_app("fake_mod_app", None) is app


def test_finds_application_attribute(make_module):
    app = Flask("a")
    make_module("fake_mod_application", application=app)
    assert locate_app("fake_mod_application", None) is app


def test_finds_single_flask_instance_any_name(make_module):
    app = Flask("a")
    make_module("fake_mod_single", my_custom_app=app)
    assert locate_app("fake_mod_single", None) is app


def test_multiple_instances_raise(make_module):
    make_module("fake_mod_multi", one=Flask("a"), two=Flask("b"))
    with pytest.raises(NoAppException):
        locate_app("fake_mod_multi", None)


def test_factory_create_app(make_module):
    app = Flask("a")
    make_module("fake_mod_factory", create_app=lambda: app)
    assert locate_app("fake_mod_factory", None) is app


def test_factory_make_app(make_module):
    app = Flask("a")
    make_module("fake_mod_make", make_app=lambda: app)
    assert locate_app("fake_mod_make", None) is app


def test_explicit_app_name(make_module):
    app1 = Flask("a")
    app2 = Flask("b")
    make_module("fake_mod_named", first=app1, second=app2)
    assert locate_app("fake_mod_named", "second") is app2


def test_explicit_factory_call(make_module):
    app = Flask("a")
    make_module("fake_mod_call", build=lambda: app)
    assert locate_app("fake_mod_call", "build()") is app


def test_explicit_factory_call_with_args(make_module):
    def build(name, debug=False):
        a = Flask(name)
        a.debug = debug
        return a

    make_module("fake_mod_args", build=build)
    app = locate_app("fake_mod_args", "build('hello', debug=True)")
    assert isinstance(app, Flask)
    assert app.import_name == "hello"
    assert app.debug is True


def test_explicit_name_not_found(make_module):
    make_module("fake_mod_missing_attr", app=Flask("a"))
    with pytest.raises(NoAppException):
        locate_app("fake_mod_missing_attr", "nope")


def test_explicit_name_not_flask(make_module):
    make_module("fake_mod_not_flask", thing=42)
    with pytest.raises(NoAppException):
        locate_app("fake_mod_not_flask", "thing")


def test_explicit_invalid_syntax(make_module):
    make_module("fake_mod_syntax", app=Flask("a"))
    with pytest.raises(NoAppException):
        locate_app("fake_mod_syntax", "app(")


def test_explicit_non_literal_args(make_module):
    make_module("fake_mod_nonliteral", build=lambda x: Flask("a"))
    with pytest.raises(NoAppException):
        locate_app("fake_mod_nonliteral", "build(some_var)")


def test_no_app_in_module_raises(make_module):
    make_module("fake_mod_empty", x=1)
    with pytest.raises(NoAppException):
        locate_app("fake_mod_empty", None)


def test_module_not_found_raises():
    with pytest.raises(NoAppException):
        locate_app("definitely_not_a_real_module_xyz", None)


def test_module_not_found_no_raise_returns_none():
    assert locate_app("definitely_not_a_real_module_xyz", None, False) is None


def test_module_not_found_no_raise_keyword():
    result = locate_app(
        "definitely_not_a_real_module_xyz", None, raise_if_not_found=False
    )
    assert result is None


def test_factory_with_wrong_signature_raises(make_module):
    make_module("fake_mod_bad_factory", create_app=lambda required: Flask("a"))
    with pytest.raises(NoAppException):
        locate_app("fake_mod_bad_factory", None)
