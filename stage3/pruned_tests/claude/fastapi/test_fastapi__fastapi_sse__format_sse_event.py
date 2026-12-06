import pytest

from fastapi.sse import format_sse_event


def test_no_fields_only_terminator():
    assert format_sse_event() == b"\n"


def test_data_only():
    assert format_sse_event(data_str="hello") == b"data: hello\n\n"


def test_returns_bytes_and_ends_with_terminator():
    out = format_sse_event(data_str="x", event="e")
    assert isinstance(out, bytes)
    assert out.endswith(b"\n\n")








def test_event_field():
    assert format_sse_event(event="update", data_str="1") == b"event: update\ndata: 1\n\n"


def test_id_field():
    assert format_sse_event(id="42") == b"id: 42\n\n"


def test_retry_field():
    assert format_sse_event(retry=3000) == b"retry: 3000\n\n"




def test_comment_field():
    assert format_sse_event(comment="keepalive") == b": keepalive\n\n"




def test_field_order():
    out = format_sse_event(comment="c", event="e", data_str="d", id="i", retry=5)
    assert out == b": c\nevent: e\ndata: d\nid: i\nretry: 5\n\n"


def test_unicode_encoded_utf8():
    out = format_sse_event(data_str="héllo ✓")
    assert out == "data: héllo ✓\n\n".encode("utf-8")




def test_positional_arguments_rejected():
    with pytest.raises(TypeError):
        format_sse_event("data")


def test_unknown_kwarg_rejected():
    with pytest.raises(TypeError):
        format_sse_event(foo="bar")
