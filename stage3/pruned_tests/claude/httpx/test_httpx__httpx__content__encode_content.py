import io

import pytest

from httpx._content import encode_content


def _read_sync(stream):
    return b"".join(stream)


def test_bytes_content():
    headers, stream = encode_content(b"hello")
    assert headers == {"Content-Length": "5"}
    assert _read_sync(stream) == b"hello"


def test_str_content_utf8_encoded():
    headers, stream = encode_content("héllo")
    body = "héllo".encode("utf-8")
    assert headers == {"Content-Length": str(len(body))}
    assert _read_sync(stream) == body


def test_empty_bytes_no_headers():
    headers, stream = encode_content(b"")
    assert headers == {}
    assert _read_sync(stream) == b""


def test_empty_str_no_headers():
    headers, stream = encode_content("")
    assert headers == {}


def test_iterator_chunked():
    def gen():
        yield b"a"
        yield b"b"

    headers, stream = encode_content(gen())
    assert headers == {"Transfer-Encoding": "chunked"}
    assert _read_sync(stream) == b"ab"


def test_list_of_bytes_chunked():
    headers, stream = encode_content([b"x", b"y"])
    assert headers == {"Transfer-Encoding": "chunked"}
    assert _read_sync(stream) == b"xy"


def test_file_like_has_content_length():
    f = io.BytesIO(b"12345")
    headers, stream = encode_content(f)
    assert headers == {"Content-Length": "5"}
    assert _read_sync(stream) == b"12345"


def test_real_file_content_length(tmp_path):
    p = tmp_path / "data.bin"
    p.write_bytes(b"abcdef")
    with open(p, "rb") as f:
        headers, stream = encode_content(f)
        assert headers == {"Content-Length": "6"}
        assert _read_sync(stream) == b"abcdef"


def test_async_iterable_chunked():
    import asyncio

    async def agen():
        yield b"1"
        yield b"2"

    headers, stream = encode_content(agen())
    assert headers == {"Transfer-Encoding": "chunked"}

    async def collect():
        return b"".join([c async for c in stream])

    assert asyncio.run(collect()) == b"12"


def test_dict_raises_type_error():
    with pytest.raises(TypeError):
        encode_content({"a": "b"})


@pytest.mark.parametrize("value", [123, 1.5, None, object()])
def test_invalid_types_raise(value):
    with pytest.raises(TypeError, match="Unexpected type for 'content'"):
        encode_content(value)


def test_bytes_stream_reusable():
    headers, stream = encode_content(b"abc")
    assert _read_sync(stream) == b"abc"
    assert _read_sync(stream) == b"abc"
