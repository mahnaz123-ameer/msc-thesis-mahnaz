import pytest
from httpx._urlparse import quote


def test_empty():
    assert quote("", safe="") == ""


def test_plain_unreserved():
    assert quote("abc-._~123", safe="") == "abc-._~123"


def test_space_escaped():
    assert quote("a b", safe="") == "a%20b"


def test_existing_escape_preserved():
    assert quote("a%20b", safe="") == "a%20b"


def test_only_escape_sequence():
    assert quote("%2F", safe="") == "%2F"


def test_lowercase_escape_preserved():
    assert quote("%2f", safe="") == "%2f"


def test_mixed_existing_and_new():
    assert quote("a%20b c", safe="") == "a%20b%20c"


def test_multiple_escape_sequences():
    assert quote("%41%42%43", safe="") == "%41%42%43"


def test_bare_percent_escaped():
    assert quote("100%", safe="") == "100%25"


def test_invalid_escape_escaped():
    assert quote("%zz", safe="") == "%25zz"


def test_incomplete_escape_escaped():
    assert quote("%2", safe="") == "%252"


def test_safe_characters_kept():
    assert quote("/path/to file", safe="/") == "/path/to%20file"


def test_unicode():
    assert quote("café", safe="") == "caf%C3%A9"


def test_unicode_around_escape():
    assert quote("é%20é", safe="") == "%C3%A9%20%C3%A9"


def test_leading_and_trailing_text():
    assert quote(" %20 ", safe="") == "%20%20%20"


def test_idempotent():
    once = quote("a b/c?d", safe="/")
    assert quote(once, safe="/") == once


def test_query_like_string():
    assert quote("q=a b&x=1", safe="=&") == "q=a%20b&x=1"


def test_none_raises():
    with pytest.raises(TypeError):
        quote(None, safe="")
