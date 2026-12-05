import pytest
from httpx._urlparse import percent_encoded


def test_empty_string():
    assert percent_encoded("", safe="") == ""


def test_unreserved_unchanged():
    s = "ABCxyz0129-._~"
    assert percent_encoded(s, safe="") == s


def test_space_encoded():
    assert percent_encoded("a b", safe="") == "a%20b"


def test_slash_encoded_when_not_safe():
    assert percent_encoded("a/b", safe="") == "a%2Fb"


def test_slash_kept_when_safe():
    assert percent_encoded("a/b", safe="/") == "a/b"


def test_multiple_safe_characters():
    assert percent_encoded("a/b?c=d", safe="/?=") == "a/b?c=d"


def test_percent_sign_encoded():
    assert percent_encoded("100%", safe="") == "100%25"


def test_existing_escape_double_encoded():
    assert percent_encoded("%20", safe="") == "%2520"


def test_reserved_characters_encoded():
    assert percent_encoded("&=+", safe="") == "%26%3D%2B"


def test_uppercase_hex():
    assert percent_encoded("#", safe="") == "%23"


def test_unicode_utf8_encoded():
    assert percent_encoded("é", safe="") == "%C3%A9"


def test_multibyte_unicode():
    assert percent_encoded("€", safe="") == "%E2%82%AC"


def test_emoji():
    assert percent_encoded("\U0001F600", safe="") == "%F0%9F%98%80"


def test_mixed():
    assert percent_encoded("hello world!", safe="") == "hello%20world%21"


def test_only_unsafe_characters():
    assert percent_encoded("  ", safe="") == "%20%20"


def test_unsafe_in_middle_with_trailing_safe():
    assert percent_encoded("a b c", safe="") == "a%20b%20c"


def test_none_string_raises():
    with pytest.raises((TypeError, AttributeError)):
        percent_encoded(None, safe="")


def test_none_safe_raises():
    with pytest.raises(TypeError):
        percent_encoded("a b", safe=None)
