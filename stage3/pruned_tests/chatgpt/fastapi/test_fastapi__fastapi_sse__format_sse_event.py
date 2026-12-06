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










def test_format_sse_event_13_default_event():
    result = format_sse_event(event=None)
    assert type(result).__name__ == 'bytes'

def test_format_sse_event_14_string_edge_event():
    result = format_sse_event(event='')
    assert type(result).__name__ == 'bytes'






