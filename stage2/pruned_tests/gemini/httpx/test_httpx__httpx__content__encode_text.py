from httpx._content import encode_text
from httpx._models import ByteStream
import pytest


def test_encode_text_normal():
    text = "Hello, World!"
    headers, stream = encode_text(text)

    assert headers == {
        "Content-Length": str(len(text.encode("utf-8"))),
        "Content-Type": "text/plain; charset=utf-8",
    }
    assert isinstance(stream, ByteStream)
    assert b"".join(stream) == text.encode("utf-8")


def test_encode_text_empty():
    text = ""
    headers, stream = encode_text(text)

    assert headers == {
        "Content-Length": "0",
        "Content-Type": "text/plain; charset=utf-8",
    }
    assert isinstance(stream, ByteStream)
    assert b"".join(stream) == b""


def test_encode_text_unicode():
    text = "こんにちは、世界！ 🚀"
    body = text.encode("utf-8")
    headers, stream = encode_text(text)

    assert headers == {
        "Content-Length": str(len(body)),
        "Content-Type": "text/plain; charset=utf-8",
    }
    assert isinstance(stream, ByteStream)
    assert b"".join(stream) == body


def test_encode_text_invalid_input():
    # encode_text expects a str; passing a non-string (e.g., int or None)
    # should raise a TypeError when calling .encode()
    with pytest.raises(AttributeError):
        encode_text(None)  # type: ignore[arg-type]

    with pytest.raises(AttributeError):
        encode_text(123)  # type: ignore[arg-type]
