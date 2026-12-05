import io
import json

import pytest

import rich
from rich import print_json
from rich.console import Console


@pytest.fixture
def buffer(monkeypatch):
    buf = io.StringIO()
    monkeypatch.setattr(rich, "_console", Console(file=buf, width=120))
    return buf


def test_json_string_round_trips(buffer):
    print_json('{"a": 1, "b": [1, 2]}')
    assert json.loads(buffer.getvalue()) == {"a": 1, "b": [1, 2]}


def test_data_argument_is_encoded(buffer):
    print_json(data={"name": "rich", "values": [1, 2, 3]})
    assert json.loads(buffer.getvalue()) == {"name": "rich", "values": [1, 2, 3]}


def test_default_indent_is_two_spaces(buffer):
    print_json(data={"a": 1})
    assert '\n  "a": 1' in buffer.getvalue()


def test_custom_indent(buffer):
    print_json(data={"a": 1}, indent=4)
    assert '\n    "a": 1' in buffer.getvalue()


def test_indent_none_is_single_line(buffer):
    print_json(data={"a": 1, "b": 2}, indent=None)
    assert buffer.getvalue().strip().count("\n") == 0


def test_sort_keys(buffer):
    print_json(data={"b": 1, "a": 2}, sort_keys=True)
    output = buffer.getvalue()
    assert output.index('"a"') < output.index('"b"')


def test_ensure_ascii_escapes_non_ascii(buffer):
    print_json(data={"text": "café"}, ensure_ascii=True)
    assert "\\u00e9" in buffer.getvalue()


def test_non_ascii_kept_by_default(buffer):
    print_json(data={"text": "café"})
    assert "café" in buffer.getvalue()


def test_default_callable_used_for_unknown_types(buffer):
    print_json(data={"s": {1}}, default=list)
    assert json.loads(buffer.getvalue()) == {"s": [1]}


def test_skip_keys_drops_unsupported_keys(buffer):
    print_json(data={(1, 2): "x", "ok": 1}, skip_keys=True)
    assert json.loads(buffer.getvalue()) == {"ok": 1}


def test_empty_object(buffer):
    print_json("{}")
    assert json.loads(buffer.getvalue()) == {}


def test_highlight_disabled(buffer):
    print_json(data=[1, 2], highlight=False)
    assert json.loads(buffer.getvalue()) == [1, 2]


def test_returns_none(buffer):
    assert print_json("[]") is None


def test_invalid_json_string_raises(buffer):
    with pytest.raises(json.JSONDecodeError):
        print_json("{not valid json")


def test_unserializable_data_raises_type_error(buffer):
    with pytest.raises(TypeError):
        print_json(data={"obj": object()})


def test_nan_disallowed_raises_value_error(buffer):
    with pytest.raises(ValueError):
        print_json(data=[float("nan")], allow_nan=False)


def test_data_must_be_keyword():
    with pytest.raises(TypeError):
        print_json("{}", {"a": 1})
