from black.output import diff
import json
import pytest


def test_diff_01_normal_example():
    result = diff(a='hello', b='hello', a_name='hello', b_name='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'

def test_diff_02_empty_string_a():
    result = diff(a='', b='hello', a_name='hello', b_name='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"--- hello\\n+++ hello\\n@@ -0,0 +1 @@\\n+hello\\n\\\\ No newline at end of file\\n"'

def test_diff_03_missing_value_a():
    result = diff(a='__missing__', b='hello', a_name='hello', b_name='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"--- hello\\n+++ hello\\n@@ -1 +1 @@\\n-__missing__\\n\\\\ No newline at end of file\\n+hello\\n\\\\ No newline at end of file\\n"'

def test_diff_04_none_input_a():
    with pytest.raises(TypeError):
        diff(a=None, b='hello', a_name='hello', b_name='hello')

def test_diff_05_alternate_value_a():
    result = diff(a='hello_edge', b='hello', a_name='hello', b_name='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"--- hello\\n+++ hello\\n@@ -1 +1 @@\\n-hello_edge\\n\\\\ No newline at end of file\\n+hello\\n\\\\ No newline at end of file\\n"'

def test_diff_06_empty_string_b():
    result = diff(a='hello', b='', a_name='hello', b_name='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"--- hello\\n+++ hello\\n@@ -1 +0,0 @@\\n-hello\\n\\\\ No newline at end of file\\n"'

def test_diff_07_missing_value_b():
    result = diff(a='hello', b='__missing__', a_name='hello', b_name='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"--- hello\\n+++ hello\\n@@ -1 +1 @@\\n-hello\\n\\\\ No newline at end of file\\n+__missing__\\n\\\\ No newline at end of file\\n"'

def test_diff_08_none_input_b():
    with pytest.raises(TypeError):
        diff(a='hello', b=None, a_name='hello', b_name='hello')

def test_diff_09_alternate_value_b():
    result = diff(a='hello', b='hello_edge', a_name='hello', b_name='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"--- hello\\n+++ hello\\n@@ -1 +1 @@\\n-hello\\n\\\\ No newline at end of file\\n+hello_edge\\n\\\\ No newline at end of file\\n"'

def test_diff_10_a_name():
    result = diff(a='hello', b='hello', a_name='Alice', b_name='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'
