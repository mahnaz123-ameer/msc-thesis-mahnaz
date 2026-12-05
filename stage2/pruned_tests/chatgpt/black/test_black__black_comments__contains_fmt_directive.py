from black.comments import contains_fmt_directive
import json
import pytest


def test_contains_fmt_directive_01_normal_example():
    result = contains_fmt_directive(comment_line='hello')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_contains_fmt_directive_02_comment_line():
    result = contains_fmt_directive(comment_line='hello world')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_contains_fmt_directive_03_empty_string_comment_line():
    result = contains_fmt_directive(comment_line='')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_contains_fmt_directive_04_missing_value_comment_line():
    result = contains_fmt_directive(comment_line='__missing__')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_contains_fmt_directive_05_none_input_comment_line():
    with pytest.raises(AttributeError):
        contains_fmt_directive(comment_line=None)

def test_contains_fmt_directive_06_alternate_value_comment_line():
    result = contains_fmt_directive(comment_line='hello_edge')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_contains_fmt_directive_07_empty_list_directives():
    result = contains_fmt_directive(comment_line='hello', directives=[])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_contains_fmt_directive_08_list_of_numbers_directives():
    result = contains_fmt_directive(comment_line='hello', directives=[1, 2, 3])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_contains_fmt_directive_09_list_of_texts_directives():
    result = contains_fmt_directive(comment_line='hello', directives=['a', 'b'])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_contains_fmt_directive_10_none_input_directives():
    with pytest.raises(TypeError):
        contains_fmt_directive(comment_line='hello', directives=None)
