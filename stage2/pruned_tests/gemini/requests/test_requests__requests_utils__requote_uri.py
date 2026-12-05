import pytest
from requests.utils import requote_uri


def test_requote_uri_normal():
    # A standard URI that needs proper quoting/normalization
    uri = "http://example.com/path with spaces/file?q=test value"
    result = requote_uri(uri)
    assert " " not in result
    assert "%20" in result


def test_requote_uri_already_quoted():
    # A URI that is already fully and correctly quoted
    uri = "http://example.com/path%20with%20spaces/file?q=test%20value"
    result = requote_uri(uri)
    assert result == "http://example.com/path%20with%20spaces/file?q=test%20value"


def test_requote_uri_mixed_quoting():
    # A URI with a mix of quoted and unquoted parts
    uri = "http://example.com/path%20with spaces/file?q=test%20value+more"
    result = requote_uri(uri)
    assert "%20" in result
    assert " " not in result


def test_requote_uri_safe_characters():
    # Ensure safe characters are preserved
    uri = "http://example.com/path/~user?q=test#frag"
    result = requote_uri(uri)
    # Tilde (~), question mark (?), equals (=) etc. should remain unquoted
    assert "~" in result
    assert "?" in result


def test_requote_uri_invalid_percent_encoding():
    # A URI with an invalid percent encoding (e.g. malformed hex) which triggers `InvalidURL`
    # e.g., '%' not followed by two hex digits
    uri = "http://example.com/path%ZZ/file"
    result = requote_uri(uri)
    # Should safely quote the bare '%' to '%25'
    assert "%25ZZ" in result or "%25" in result


def test_requote_uri_empty_string():
    assert requote_uri("") == ""


def test_requote_uri_unicode():
    # Unicode characters should be properly handled/quoted
    uri = "http://example.com/café"
    result = requote_uri(uri)
    assert "caf%C3%A9" in result or "café" in result
