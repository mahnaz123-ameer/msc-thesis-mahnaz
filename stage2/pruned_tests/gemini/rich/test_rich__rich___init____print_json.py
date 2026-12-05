import pytest
from rich import print_json


def test_print_json_with_json_string(capsys):
    json_str = '{"name": "Rich", "active": true}'
    print_json(json_str)
    captured = capsys.readouterr()
    assert "name" in captured.out
    assert "Rich" in captured.out


def test_print_json_with_data(capsys):
    data = {"hello": "world", "number": 42}
    print_json(data=data)
    captured = capsys.readouterr()
    assert "hello" in captured.out
    assert "world" in captured.out
    assert "42" in captured.out


def test_print_json_neither_provided(capsys):
    # If neither json nor data is provided, it typically prints null or raises/handles internally.
    # Let's verify it executes without crashing.
    print_json()
    captured = capsys.readouterr()
    assert len(captured.out) > 0


def test_print_json_invalid_json_string():
    invalid_json = '{"name": "Rich"'  # Missing closing brace
    with pytest.raises(Exception):
        print_json(json=invalid_json)


def test_print_json_with_custom_indent(capsys):
    data = {"a": 1}
    print_json(data=data, indent=4)
    captured = capsys.readouterr()
    assert "    " in captured.out


def test_print_json_with_sort_keys(capsys):
    data = {"b": 2, "a": 1}
    print_json(data=data, sort_keys=True)
    captured = capsys.readouterr()
    # 'a' should appear before 'b' in sorted output
    a_pos = captured.out.index('"a"')
    b_pos = captured.out.index('"b"')
    assert a_pos < b_pos


def test_print_json_with_default_callable(capsys):
    class CustomObj:
        def __str__(self):
            return "custom"

    data = {"obj": CustomObj()}
    print_json(data=data, default=str)
    captured = capsys.readouterr()
    assert "custom" in captured.out
