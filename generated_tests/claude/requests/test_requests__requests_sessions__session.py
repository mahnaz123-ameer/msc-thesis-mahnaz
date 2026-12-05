import pytest
from requests.sessions import session
from requests.sessions import Session


def test_returns_session_instance():
    s = session()
    try:
        assert isinstance(s, Session)
    finally:
        s.close()


def test_returns_new_instance_each_call():
    a = session()
    b = session()
    try:
        assert a is not b
    finally:
        a.close()
        b.close()


def test_usable_as_context_manager():
    with session() as s:
        assert isinstance(s, Session)


def test_has_default_attributes():
    with session() as s:
        assert "User-Agent" in s.headers
        assert s.cookies is not None
        assert s.max_redirects > 0


def test_has_http_and_https_adapters():
    with session() as s:
        assert "http://" in s.adapters
        assert "https://" in s.adapters


def test_headers_not_shared_between_sessions():
    with session() as a, session() as b:
        a.headers["X-Test"] = "1"
        assert "X-Test" not in b.headers


def test_close_can_be_called_twice():
    s = session()
    s.close()
    s.close()


def test_takes_no_arguments():
    with pytest.raises(TypeError):
        session("http://example.com")
