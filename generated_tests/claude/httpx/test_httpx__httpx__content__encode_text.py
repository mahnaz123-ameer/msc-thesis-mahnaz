import pytest
from httpx._content import encode_text


def _read(stream):
    return b"".join(stream)


def test_encode_text_basic_headers():
    headers, _ = encode_text("Hello, world!")
    assert headers == {
        "Content-Length": "13",
        "Content-Type": "text/plain; charset=utf-8",
    }


def test_encode_text_basic_body():
    _, stream = encode_text("Hello, world!")
    assert _read(stream) == b"Hello, world!"


def test_encode_text_returns_tuple_of_two():
    result = encode_text("abc")
    assert isinstance(result, tuple) and len(result) == 2


def test_encode_text_empty_string():
    headers, stream = encode_text("")
    assert headers["Content-Length"] == "0"
    assert _read(stream) == b""


def test_encode_text_content_length_is_string():
    headers, _ = encode_text("abc")
    assert headers["Content-Length"] == "3"
    assert isinstance(headers["Content-Length"], str)


def test_encode_text_multibyte_characters():
    text = "über 中文"
    headers, stream = encode_text(text)
    body = text.encode("utf-8")
    assert headers["Content-Length"] == str(len(body))
    assert _read(stream) == body


def test_encode_text_emoji_length():
    headers, _ = encode_text("\U0001F680")
    assert headers["Content-Length"] == "4"


def test_encode_text_whitespace_and_newlines_preserved():
    text = "  line1\r\nline2\t\n"
    headers, stream = encode_text(text)
    assert _read(stream) == text.encode()
    assert headers["Content-Length"] == str(len(text))


def test_encode_text_null_character():
    headers, stream = encode_text("a\x00b")
    assert _read(stream) == b"a\x00b"
    assert headers["Content-Length"] == "3"


def test_encode_text_large_input():
    text = "x" * 1_000_000
    headers, stream = encode_text(text)
    assert headers["Content-Length"] == "1000000"
    assert _read(stream) == text.encode()


def test_encode_text_bytes_input_raises_attribute_error():
    with pytest.raises(AttributeError):
        encode_text(b"bytes")


def test_encode_text_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        encode_text(None)


def test_encode_text_int_raises_attribute_error():
    with pytest.raises(AttributeError):
        encode_text(123)


def test_encode_text_lone_surrogate_raises_unicode_error():
    with pytest.raises(UnicodeEncodeError):
        encode_text("\udfff")
