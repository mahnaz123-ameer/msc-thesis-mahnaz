import dataclasses
import datetime
import decimal
import json
import uuid

import pytest
from flask import Flask

from flask.json import dumps


@pytest.fixture
def app():
    app = Flask(__name__)
    app.config["TESTING"] = True
    return app


def test_dict_without_app():
    assert json.loads(dumps({"a": 1, "b": [1, 2]})) == {"a": 1, "b": [1, 2]}


def test_basic_types_without_app():
    assert dumps(1) == "1"
    assert dumps("x") == '"x"'
    assert dumps(None) == "null"
    assert dumps(True) == "true"
    assert dumps([]) == "[]"
    assert dumps({}) == "{}"


def test_kwargs_passed_through_without_app():
    assert dumps({"b": 1, "a": 2}, sort_keys=True) == '{"a": 2, "b": 1}'


def test_indent_kwarg():
    assert dumps({"a": 1}, indent=2) == '{\n  "a": 1\n}'


def test_decimal_serialized_as_string():
    assert dumps(decimal.Decimal("10.50")) == '"10.50"'


def test_uuid_serialized_as_string():
    u = uuid.UUID("12345678-1234-5678-1234-567812345678")
    assert dumps(u) == '"12345678-1234-5678-1234-567812345678"'


def test_date_serialized_as_http_date():
    result = json.loads(dumps(datetime.date(2024, 1, 2)))
    assert "02 Jan 2024" in result


def test_dataclass_serialized_as_dict():
    @dataclasses.dataclass
    class Point:
        x: int
        y: int

    assert json.loads(dumps(Point(1, 2))) == {"x": 1, "y": 2}


def test_html_object_serialized():
    class Markup:
        def __html__(self):
            return "<b>hi</b>"

    assert json.loads(dumps(Markup())) == "<b>hi</b>"


def test_custom_default_overrides_builtin_default():
    class Thing:
        pass

    assert dumps(Thing(), default=lambda o: "thing") == '"thing"'


def test_unserializable_object_raises_type_error():
    with pytest.raises(TypeError):
        dumps(object())


def test_set_raises_type_error():
    with pytest.raises(TypeError):
        dumps({1, 2, 3})


def test_non_string_keys_invalid_raises_type_error():
    with pytest.raises(TypeError):
        dumps({(1, 2): "x"})


def test_unicode_escaped_by_default():
    assert dumps("é") == '"\\u00e9"'


def test_ensure_ascii_false():
    assert dumps("é", ensure_ascii=False) == '"é"'


def test_with_app_uses_app_provider(app):
    with app.app_context():
        assert json.loads(dumps({"a": [1, 2]})) == {"a": [1, 2]}


def test_with_app_sorts_keys_by_default(app):
    with app.app_context():
        assert dumps({"b": 1, "a": 2}) == '{"a": 2, "b": 1}'


def test_with_app_decimal(app):
    with app.app_context():
        assert dumps(decimal.Decimal("1.5")) == '"1.5"'


def test_with_app_calls_provider_dumps(app, monkeypatch):
    calls = []

    def fake_dumps(obj, **kwargs):
        calls.append((obj, kwargs))
        return "custom"

    monkeypatch.setattr(app.json, "dumps", fake_dumps)
    with app.app_context():
        assert dumps({"x": 1}, indent=4) == "custom"
    assert calls == [({"x": 1}, {"indent": 4})]


def test_with_app_unserializable_raises_type_error(app):
    with app.app_context():
        with pytest.raises(TypeError):
            dumps(object())
