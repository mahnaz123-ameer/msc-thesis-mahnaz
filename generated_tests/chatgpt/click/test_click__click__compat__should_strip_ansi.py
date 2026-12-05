from click._compat import should_strip_ansi
import json
import pytest


def test_should_strip_ansi_01_normal_example():
    result = should_strip_ansi()
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_should_strip_ansi_02_default_color():
    result = should_strip_ansi(color=None)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_should_strip_ansi_03_no_color():
    result = should_strip_ansi(color=False)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'
