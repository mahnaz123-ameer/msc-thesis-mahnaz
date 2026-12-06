import pytest
from fastapi.sse import format_sse_event


def test_format_sse_event_empty():
    assert format_sse_event() == b"\n"


def test_format_sse_event_all_fields():
    raw = format_sse_event(
        comment="keepalive",
        event="update",
        data_str='{"ok": true}',
        id="42",
        retry=3000,
    )
    assert raw == b': keepalive\nevent: update\ndata: {"ok": true}\nid: 42\nretry: 3000\n\n'


def test_format_sse_event_multiline_data_and_comment():
    raw = format_sse_event(comment="c1\nc2", data_str="line1\nline2")
    assert raw == b": c1\n: c2\ndata: line1\ndata: line2\n\n"
