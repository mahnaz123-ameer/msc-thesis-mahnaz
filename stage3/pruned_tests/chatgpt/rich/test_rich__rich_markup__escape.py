from rich.markup import escape
import json
import pytest


def test_escape_01_normal_example():
    result = escape(markup='[red]')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"\\\\[red]"'




def test_escape_05_from_the_library_s_tests_markup():
    result = escape(markup='C:\\')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"C:\\\\\\\\"'





def test_escape_10_none_input_markup():
    with pytest.raises(TypeError):
        escape(markup=None)
