import io
import pytest
from httpx._content import encode_content
from httpx._content import AsyncIteratorByteStream, ByteStream, IteratorByteStream


def test_encode_content_str_and_bytes():
    headers, stream = encode_content("hello")
    assert headers == {"Content-Length": "5"}
    assert isinstance(stream, ByteStream)
    assert b"".join(stream) == b"hello"

    headers_empty, stream_empty = encode_content(b"")
    assert headers_empty == {}
    assert b"".join(stream_empty) == b""


def test_encode_content_seekable_iterable():
    buf = io.BytesIO(b"abc")
    headers, stream = encode_content(buf)
    assert headers == {"Content-Length": "3"}
    assert isinstance(stream, IteratorByteStream)


def test_encode_content_generator_uses_chunked():
    def gen():
        yield b"a"
        yield b"b"

    headers, stream = encode_content(gen())
    assert headers == {"Transfer-Encoding": "chunked"}
    assert isinstance(stream, IteratorByteStream)


def test_encode_content_async_iterable():
    async def agen():
        yield b"a"

    headers, stream = encode_content(agen())
    assert headers == {"Transfer-Encoding": "chunked"}
    assert isinstance(stream, AsyncIteratorByteStream)


def test_encode_content_dict_raises_type_error():
    with pytest.raises(TypeError):
        encode_content({"a": "b"})  # type: ignore[arg-type]


def test_encode_content_int_raises_type_error():
    with pytest.raises(TypeError):
        encode_content(123)  # type: ignore[arg-type]
