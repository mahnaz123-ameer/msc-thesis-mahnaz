from fastapi.sse import format_sse_event
import pytest


def test_format_sse_event_01_baseline_example():
    result = format_sse_event()
    assert type(result).__name__ == 'bytes'

def test_format_sse_event_02_from_the_library_s_tests_data_():
    result = format_sse_event(data_str='Hello\n')
    assert type(result).__name__ == 'bytes'

def test_format_sse_event_03_default_data_str():
    result = format_sse_event(data_str=None)
    assert type(result).__name__ == 'bytes'

def test_format_sse_event_04_string_edge_data_str():
    result = format_sse_event(data_str='')
    assert type(result).__name__ == 'bytes'

def test_format_sse_event_05_string_edge_data_str():
    result = format_sse_event(data_str='x')
    assert type(result).__name__ == 'bytes'

def test_format_sse_event_06_string_edge_data_str():
    result = format_sse_event(data_str='test')
    assert type(result).__name__ == 'bytes'

def test_format_sse_event_07_string_edge_data_str():
    result = format_sse_event(data_str='__missing__')
    assert type(result).__name__ == 'bytes'

def test_format_sse_event_08_string_edge_data_str():
    result = format_sse_event(data_str='/')
    assert type(result).__name__ == 'bytes'

def test_format_sse_event_09_string_edge_data_str():
    result = format_sse_event(data_str='0')
    assert type(result).__name__ == 'bytes'

def test_format_sse_event_10_string_edge_data_str():
    result = format_sse_event(data_str='https://example.com')
    assert type(result).__name__ == 'bytes'

def test_format_sse_event_11_string_edge_data_str():
    result = format_sse_event(data_str='aaaaaaaaaaaaaaaaaaaa')
    assert type(result).__name__ == 'bytes'

def test_format_sse_event_12_string_edge_data_str():
    result = format_sse_event(data_str='invalid')
    assert type(result).__name__ == 'bytes'

def test_format_sse_event_13_default_event():
    result = format_sse_event(event=None)
    assert type(result).__name__ == 'bytes'

def test_format_sse_event_14_string_edge_event():
    result = format_sse_event(event='')
    assert type(result).__name__ == 'bytes'

def test_format_sse_event_15_string_edge_event():
    result = format_sse_event(event='x')
    assert type(result).__name__ == 'bytes'

def test_format_sse_event_16_string_edge_event():
    result = format_sse_event(event='test')
    assert type(result).__name__ == 'bytes'

def test_format_sse_event_17_string_edge_event():
    result = format_sse_event(event='__missing__')
    assert type(result).__name__ == 'bytes'

def test_format_sse_event_18_string_edge_event():
    result = format_sse_event(event='/')
    assert type(result).__name__ == 'bytes'

def test_format_sse_event_19_string_edge_event():
    result = format_sse_event(event='0')
    assert type(result).__name__ == 'bytes'

def test_format_sse_event_20_string_edge_event():
    result = format_sse_event(event='https://example.com')
    assert type(result).__name__ == 'bytes'
