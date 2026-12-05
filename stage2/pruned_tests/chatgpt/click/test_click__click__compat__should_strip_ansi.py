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

def test_should_strip_ansi_additional_04_edge_value_stream():
    result = should_strip_ansi(stream='')
    assert type(result).__name__ == 'bool'

def test_should_strip_ansi_additional_05_edge_value_stream():
    result = should_strip_ansi(stream=0)
    assert type(result).__name__ == 'bool'

def test_should_strip_ansi_additional_06_edge_value_stream():
    result = should_strip_ansi(stream=1)
    assert type(result).__name__ == 'bool'

def test_should_strip_ansi_additional_07_edge_value_stream():
    result = should_strip_ansi(stream=[])
    assert type(result).__name__ == 'bool'

def test_should_strip_ansi_additional_08_edge_value_stream():
    result = should_strip_ansi(stream={})
    assert type(result).__name__ == 'bool'

def test_should_strip_ansi_additional_09_combined_edge_values():
    result = should_strip_ansi(stream='', color=False)
    assert type(result).__name__ == 'bool'

def test_should_strip_ansi_additional_10_combined_edge_values():
    result = should_strip_ansi(stream=0, color=None)
    assert type(result).__name__ == 'bool'
