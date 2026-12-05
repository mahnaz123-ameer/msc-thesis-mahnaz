from types import SimpleNamespace
import pytest
from httpx._main import trace


def test_trace_connect_tcp_started_verbose(monkeypatch):
    printed = []
    monkeypatch.setattr("rich.console.Console.print", lambda self, msg: printed.append(msg))
    trace("connection.connect_tcp.started", {"host": "example.com"}, verbose=True)
    assert any("example.com" in m for m in printed)


def test_trace_connect_tcp_started_non_verbose_silent(monkeypatch):
    printed = []
    monkeypatch.setattr("rich.console.Console.print", lambda self, msg: printed.append(msg))
    trace("connection.connect_tcp.started", {"host": "example.com"}, verbose=False)
    assert printed == []


def test_trace_connect_tcp_complete_verbose(monkeypatch):
    printed = []
    monkeypatch.setattr("rich.console.Console.print", lambda self, msg: printed.append(msg))
    stream = SimpleNamespace(get_extra_info=lambda key: ("127.0.0.1", 8080))
    trace("connection.connect_tcp.complete", {"return_value": stream}, verbose=True)
    assert any("127.0.0.1" in m and "8080" in m for m in printed)


def test_trace_http11_receive_response_headers(monkeypatch):
    called = []
    monkeypatch.setattr(
        "httpx._main.print_response_headers",
        lambda ver, status, reason, headers: called.append((ver, status, reason, headers)),
    )
    trace(
        "http11.receive_response_headers.complete",
        {"return_value": (b"HTTP/1.1", 200, b"OK", [(b"content-type", b"text/plain")])},
    )
    assert called == [(b"HTTP/1.1", 200, b"OK", [(b"content-type", b"text/plain")])]


def test_trace_unknown_event_is_noop():
    trace("unknown.event", {}, verbose=True)
