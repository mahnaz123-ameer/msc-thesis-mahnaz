import json
import pytest
from httpx._content import encode_response


def test_encode_response_empty():
    headers, stream = encode_response()
    assert headers == {}
    assert b"".join(stream) == b""


def test_encode_response_content_bytes():
    headers, stream = encode_response(content=b"hello")
    assert headers == {"Content-Length": "5"}
    assert b"".join(stream) == b"hello"


def test_encode_response_text():
    headers, stream = encode_response(text="hi")
    assert headers["Content-Type"] == "text/plain; charset=utf-8"
    assert headers["Content-Length"] == "2"
    assert b"".join(stream) == b"hi"


def test_encode_response_html():
    headers, stream = encode_response(html="<p>hi</p>")
    assert headers["Content-Type"] == "text/html; charset=utf-8"
    assert b"".join(stream) == b"<p>hi</p>"


def test_encode_response_json():
    headers, stream = encode_response(json={"a": 1})
    assert headers["Content-Type"] == "application/json"
    assert json.loads(b"".join(stream)) == {"a": 1}


def test_encode_response_content_takes_precedence():
    headers, stream = encode_response(content=b"raw", text="ignored")
    assert headers == {"Content-Length": "3"}
    assert b"".join(stream) == b"raw"
