import pytest

from httpx._main import trace


class FakeStream:
    def __init__(self, extra):
        self.extra = extra

    def get_extra_info(self, key):
        return self.extra.get(key)


def test_unknown_event_prints_nothing(capsys):
    trace("some.unknown.event", {})
    out = capsys.readouterr().out
    assert out == ""


def test_connect_started_verbose(capsys):
    trace("connection.connect_tcp.started", {"host": "example.com"}, verbose=True)
    out = capsys.readouterr().out
    assert "Connecting to 'example.com'" in out


def test_connect_started_not_verbose(capsys):
    trace("connection.connect_tcp.started", {"host": "example.com"}, verbose=False)
    assert capsys.readouterr().out == ""


def test_connect_complete_verbose(capsys):
    stream = FakeStream({"server_addr": ("93.184.216.34", 443)})
    trace("connection.connect_tcp.complete", {"return_value": stream}, verbose=True)
    out = capsys.readouterr().out
    assert "Connected to '93.184.216.34' on port 443" in out


def test_connect_complete_not_verbose(capsys):
    trace("connection.connect_tcp.complete", {"return_value": None})
    assert capsys.readouterr().out == ""


def test_response_headers_printed_without_verbose(capsys):
    headers = [(b"Content-Type", b"text/plain"), (b"X-Test", b"1")]
    trace(
        "http11.receive_response_headers.complete",
        {"return_value": (b"HTTP/1.1", 200, b"OK", headers)},
    )
    out = capsys.readouterr().out
    assert "HTTP/1.1" in out
    assert "200" in out
    assert "OK" in out
    assert "Content-Type" in out
    assert "text/plain" in out


def test_http2_response_headers(capsys):
    trace(
        "http2.receive_response_headers.complete",
        {"return_value": (404, [(b"server", b"x")])},
    )
    out = capsys.readouterr().out
    assert "HTTP/2" in out
    assert "404" in out


def test_request_headers_not_verbose_prints_nothing(capsys):
    trace("http11.send_request_headers.started", {"request": None})
    assert capsys.readouterr().out == ""


def test_request_headers_verbose(capsys):
    import httpcore

    request = httpcore.Request("GET", "https://example.com/path", headers=[(b"Host", b"example.com")])
    trace("http11.send_request_headers.started", {"request": request}, verbose=True)
    out = capsys.readouterr().out
    assert "GET" in out
    assert "/path" in out
    assert "example.com" in out


def test_missing_info_key_raises():
    with pytest.raises(KeyError):
        trace("connection.connect_tcp.started", {}, verbose=True)


def test_missing_return_value_raises():
    with pytest.raises(KeyError):
        trace("http11.receive_response_headers.complete", {})


def test_returns_none(capsys):
    assert trace("x", {}) is None
