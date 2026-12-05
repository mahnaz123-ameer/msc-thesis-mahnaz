from rich.markup import escape
import json
import pytest


def test_escape_01_normal_example():
    result = escape(markup='[red]')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"\\\\[red]"'

def test_escape_02_from_the_library_s_tests_markup():
    result = escape(markup='\\[red]')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"\\\\\\\\\\\\[red]"'

def test_escape_03_from_the_library_s_tests_markup():
    result = escape(markup='\\\\[red]')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"\\\\\\\\\\\\\\\\\\\\[red]"'

def test_escape_04_from_the_library_s_tests_markup():
    result = escape(markup='\\\\\\[red]')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"\\\\\\\\\\\\\\\\\\\\\\\\\\\\[red]"'

def test_escape_05_from_the_library_s_tests_markup():
    result = escape(markup='C:\\')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"C:\\\\\\\\"'

def test_escape_06_from_the_library_s_tests_markup():
    result = escape(markup='foo[bar]')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"foo\\\\[bar]"'

def test_escape_07_example_markup():
    result = escape(markup='[bold]Hello[/bold]')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"\\\\[bold]Hello\\\\[/bold]"'

def test_escape_08_empty_string_markup():
    result = escape(markup='')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'

def test_escape_09_missing_value_markup():
    result = escape(markup='__missing__')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"__missing__"'

def test_escape_10_none_input_markup():
    with pytest.raises(TypeError):
        escape(markup=None)
