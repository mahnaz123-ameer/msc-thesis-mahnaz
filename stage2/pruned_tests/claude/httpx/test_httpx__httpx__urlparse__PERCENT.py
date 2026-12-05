import pytest
from httpx._urlparse import PERCENT


def test_percent_single_ascii_char():
    assert PERCENT("a") == "%61"


def test_percent_space():
    assert PERCENT(" ") == "%20"


def test_percent_multiple_chars():
    assert PERCENT("abc") == "%61%62%63"


def test_percent_reserved_characters():
    assert PERCENT("/") == "%2F"
    assert PERCENT("?") == "%3F"
    assert PERCENT("#") == "%23"
    assert PERCENT("%") == "%25"


def test_percent_uses_uppercase_hex():
    result = PERCENT("\n:")
    assert result == "%0A%3A"
    assert result == result.upper()


def test_percent_two_byte_utf8():
    assert PERCENT("é") == "%C3%A9"


def test_percent_three_byte_utf8():
    assert PERCENT("€") == "%E2%82%AC"


def test_percent_four_byte_utf8():
    assert PERCENT("\U0001F600") == "%F0%9F%98%80"


def test_percent_null_byte():
    assert PERCENT("\x00") == "%00"


def test_percent_high_ascii_boundary():
    assert PERCENT("\x7f") == "%7F"


def test_percent_empty_string():
    assert PERCENT("") == ""


def test_percent_output_length_is_three_times_bytes():
    s = "héllo 世界"
    assert len(PERCENT(s)) == 3 * len(s.encode("utf-8"))


def test_percent_every_token_starts_with_percent():
    result = PERCENT("xyz!")
    tokens = [result[i:i + 3] for i in range(0, len(result), 3)]
    assert all(t.startswith("%") and len(t) == 3 for t in tokens)


def test_percent_round_trip_with_urllib():
    from urllib.parse import unquote

    s = "a b/c?d=é&\U0001F600"
    assert unquote(PERCENT(s)) == s


def test_percent_returns_str():
    assert isinstance(PERCENT("x"), str)


def test_percent_bytes_input_raises_attribute_error():
    with pytest.raises(AttributeError):
        PERCENT(b"abc")


def test_percent_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        PERCENT(None)


def test_percent_int_raises_attribute_error():
    with pytest.raises(AttributeError):
        PERCENT(42)


def test_percent_lone_surrogate_raises_unicode_error():
    with pytest.raises(UnicodeEncodeError):
        PERCENT("\ud800")
