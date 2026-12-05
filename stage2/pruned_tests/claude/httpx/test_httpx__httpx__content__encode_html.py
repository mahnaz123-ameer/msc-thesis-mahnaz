import pytest
from httpx._content import encode_html


def _read(stream):
    return b"".join(stream)


def test_encode_html_basic_headers():
    headers, _ = encode_html("<p>Hello</p>")
    assert headers == {
        "Content-Length": "12",
        "Content-Type": "text/html; charset=utf-8",
    }


def test_encode_html_basic_body():
    _, stream = encode_html("<p>Hello</p>")
    assert _read(stream) == b"<p>Hello</p>"


def test_encode_html_returns_tuple_of_two():
    result = encode_html("<html></html>")
    assert isinstance(result, tuple)
    assert len(result) == 2


def test_encode_html_content_length_is_string():
    headers, _ = encode_html("<b>x</b>")
    assert isinstance(headers["Content-Length"], str)


def test_encode_html_empty_string():
    headers, stream = encode_html("")
    assert headers["Content-Length"] == "0"
    assert _read(stream) == b""


def test_encode_html_unicode_length_in_bytes():
    html = "<p>café ☃</p>"
    headers, stream = encode_html(html)
    body = html.encode("utf-8")
    assert headers["Content-Length"] == str(len(body))
    assert int(headers["Content-Length"]) > len(html)
    assert _read(stream) == body


def test_encode_html_emoji():
    html = "\U0001F600"
    headers, stream = encode_html(html)
    assert headers["Content-Length"] == "4"
    assert _read(stream) == b"\xf0\x9f\x98\x80"


def test_encode_html_multiline_document():
    html = "<!DOCTYPE html>\n<html>\n<body>Hi</body>\n</html>\n"
    headers, stream = encode_html(html)
    assert headers["Content-Length"] == str(len(html))
    assert _read(stream) == html.encode("utf-8")


def test_encode_html_large_document():
    html = "<div>" + "a" * 100_000 + "</div>"
    headers, stream = encode_html(html)
    assert headers["Content-Length"] == str(len(html))
    assert _read(stream) == html.encode()


def test_encode_html_stream_can_be_iterated_twice():
    _, stream = encode_html("<i>x</i>")
    assert _read(stream) == b"<i>x</i>"
    assert _read(stream) == b"<i>x</i>"


def test_encode_html_bytes_input_raises_attribute_error():
    with pytest.raises(AttributeError):
        encode_html(b"<p>bytes</p>")


def test_encode_html_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        encode_html(None)


def test_encode_html_lone_surrogate_raises_unicode_error():
    with pytest.raises(UnicodeEncodeError):
        encode_html("\ud800")
