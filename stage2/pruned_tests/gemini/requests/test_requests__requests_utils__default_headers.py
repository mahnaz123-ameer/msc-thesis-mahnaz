import pytest
from requests.utils import default_headers
from requests.structures import CaseInsensitiveDict


def test_default_headers_return_type():
    """Test that default_headers returns an instance of CaseInsensitiveDict."""
    headers = default_headers()
    assert isinstance(headers, CaseInsensitiveDict)


def test_default_headers_keys_and_values():
    """Test that default_headers contains the expected standard keys and values."""
    headers = default_headers()
    
    assert "User-Agent" in headers
    assert "Accept-Encoding" in headers
    assert "Accept" in headers
    assert "Connection" in headers

    assert headers["Accept"] == "*/*"
    assert headers["Connection"] == "keep-alive"
    assert isinstance(headers["User-Agent"], str)
    assert len(headers["User-Agent"]) > 0
    assert isinstance(headers["Accept-Encoding"], str)
    assert len(headers["Accept-Encoding"]) > 0


def test_default_headers_case_insensitivity():
    """Test that the returned CaseInsensitiveDict is indeed case-insensitive for header lookups."""
    headers = default_headers()
    
    assert headers.get("user-agent") == headers["User-Agent"]
    assert headers.get("ACCEPT") == "*/*"
    assert headers.get("connection") == "keep-alive"
    assert headers.get("accept-encoding") == headers["Accept-Encoding"]


def test_default_headers_mutability():
    """Test that modifications to the returned headers do not affect subsequent calls (new instance per call)."""
    headers1 = default_headers()
    headers1["X-Custom-Header"] = "test-value"

    headers2 = default_headers()
    assert "X-Custom-Header" not in headers2
