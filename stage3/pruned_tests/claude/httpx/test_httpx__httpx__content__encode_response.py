import json as jsonlib

import pytest
from httpx._content import encode_response


def read(stream):
    return b"".join(stream)


def test_no_arguments_empty():
    headers, stream = encode_response()
    assert headers == {}
    assert read(stream) == b""


def test_bytes_content():
    headers, stream = encode_response(content=b"hello")
    assert headers == {"Content-Length": "5"}
    assert read(stream) == b"hello"


def test_str_content_encoded_utf8():
    headers, stream = encode_response(content="héllo")
    body = "héllo".encode("utf-8")
    assert headers["Content-Length"] == str(len(body))
    assert read(stream) == body


def test_text():
    headers, stream = encode_response(text="Hello, world!")
    assert headers["Content-Type"] == "text/plain; charset=utf-8"
    assert headers["Content-Length"] == "13"
    assert read(stream) == b"Hello, world!"


def test_html():
    headers, stream = encode_response(html="<h1>Hi</h1>")
    assert headers["Content-Type"] == "text/html; charset=utf-8"
    assert read(stream) == b"<h1>Hi</h1>"


def test_json():
    headers, stream = encode_response(json={"a": 1, "b": [1, 2]})
    assert headers["Content-Type"] == "application/json"
    body = read(stream)
    assert jsonlib.loads(body) == {"a": 1, "b": [1, 2]}
    assert headers["Content-Length"] == str(len(body))


def test_json_list():
    headers, stream = encode_response(json=[1, 2, 3])
    assert jsonlib.loads(read(stream)) == [1, 2, 3]


def test_json_unicode():
    headers, stream = encode_response(json={"x": "ü"})
    assert jsonlib.loads(read(stream).decode("utf-8")) == {"x": "ü"}


def test_content_takes_precedence():
    headers, stream = encode_response(content=b"c", text="t", html="h", json={"j": 1})
    assert read(stream) == b"c"
    assert "Content-Type" not in headers


def test_text_precedes_html_and_json():
    headers, stream = encode_response(text="t", html="h", json={"j": 1})
    assert read(stream) == b"t"
    assert headers["Content-Type"].startswith("text/plain")


def test_html_precedes_json():
    headers, stream = encode_response(html="h", json={"j": 1})
    assert read(stream) == b"h"
    assert headers["Content-Type"].startswith("text/html")


def test_empty_text_still_encoded():
    headers, stream = encode_response(text="")
    assert headers["Content-Type"] == "text/plain; charset=utf-8"
    assert read(stream) == b""


def test_falsy_json_values_encoded():
    headers, stream = encode_response(json=0)
    assert headers["Content-Type"] == "application/json"
    assert read(stream) == b"0"


def test_iterator_content_chunked():
    def gen():
        yield b"a"
        yield b"b"

    headers, stream = encode_response(content=gen())
    assert headers == {"Transfer-Encoding": "chunked"}
    assert read(stream) == b"ab"


def test_async_iteration_of_bytes_stream():
    import asyncio

    headers, stream = encode_response(content=b"xyz")

    async def collect():
        return b"".join([chunk async for chunk in stream])

    assert asyncio.run(collect()) == b"xyz"


def test_invalid_content_type_raises():
    with pytest.raises(TypeError):
        encode_response(content=123)


def test_invalid_json_raises():
    with pytest.raises(TypeError):
        encode_response(json={"a": object()})


def test_nan_json_raises():
    with pytest.raises(ValueError):
        encode_response(json=float("nan"))
