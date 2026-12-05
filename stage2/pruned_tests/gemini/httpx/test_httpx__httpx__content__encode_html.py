import pytest
from httpx._content import encode_html
from httpx._models import ByteStream


def test_encode_html_normal():
    html = "<html><body>Hello, World!</body></html>"
    headers, stream = encode_html(html)

    assert headers == {
        "Content-Length": str(len(html.encode("utf-8"))),
        "Content-Type": "text/html; charset=utf-8",
    }
    assert isinstance(stream, ByteStream)
    assert b"".join(stream) == html.encode("utf-8")


def test_encode_html_empty():
    html = ""
    headers, stream = encode_html(html)

    assert headers == {
        "Content-Length": "0",
        "Content-Type": "text/html; charset=utf-8",
    }
    assert isinstance(stream, ByteStream)
    assert b"".join(stream) == b""


def test_encode_html_unicode():
    html = "<div>Héllo, Wörld! 🚀</div>"
    body = html.encode("utf-8")
    headers, stream = encode_html(html)

    assert headers == {
        "Content-Length": str(len(body)),
        "Content-Type": "text/html; charset=utf-8",
    }
    assert isinstance(stream, ByteStream)
    assert b"".join(stream) == body


def test_encode_html_invalid_input():
    # encode_html expects a str. Passing non-string inputs should raise a TypeError.
    with pytest.raises(TypeError):
        encode_html(None)  # type: ignore

    with pytest.raises(AttributeError):
        encode_html(123)  # type: ignore
