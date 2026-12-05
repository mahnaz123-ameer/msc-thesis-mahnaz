from httpx._urlparse import PERCENT
import pytest


def test_percent_ascii_characters():
    # Normal case: standard ASCII characters should be percent-encoded
    assert PERCENT("abc") == "%61%62%63"
    assert PERCENT("ABC") == "%41%42%43"
    assert PERCENT("123") == "%31%32%33"


def test_percent_special_characters():
    # Edge case: spaces, punctuation, and symbols
    assert PERCENT(" ") == "%20"
    assert PERCENT("!") == "%21"
    assert PERCENT("?=/") == "%3F%3D%2F"


def test_percent_unicode_utf8():
    # Normal/Edge case: Multi-byte UTF-8 characters (e.g., emojis, accented letters)
    # 'é' in utf-8 is 0xC3 0xA9
    assert PERCENT("é") == "%C3%A9"
    # Emoji '😀' in utf-8 is 0xF0 0x9F 0x98 0x80
    assert PERCENT("😀") == "%F0%9F%98%80"


def test_percent_empty_string():
    # Edge case: empty string should return an empty string
    assert PERCENT("") == ""


def test_percent_already_encoded():
    # Normal case: passing already encoded strings should percent-encode the '%' character itself
    assert PERCENT("%20") == "%25%32%30"
