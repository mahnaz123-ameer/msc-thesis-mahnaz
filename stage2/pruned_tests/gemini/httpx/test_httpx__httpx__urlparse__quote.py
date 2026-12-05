import pytest
from httpx._urlparse import quote


def test_quote_preserves_existing_percent_escapes():
    assert quote("a%20b c", safe="") == "a%20b%20c"


def test_quote_escapes_lone_percent():
    assert quote("100% done", safe="") == "100%25%20done"


def test_quote_respects_safe_chars():
    assert quote("/path/to/file%2F1", safe="/") == "/path/to/file%2F1"


def test_quote_empty_string():
    assert quote("", safe="") == ""


def test_quote_invalid_input():
    with pytest.raises(TypeError):
        quote(None, safe="")  # type: ignore[arg-type]
