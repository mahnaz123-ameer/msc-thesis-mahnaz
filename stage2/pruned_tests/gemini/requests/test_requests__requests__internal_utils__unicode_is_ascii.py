import pytest
from requests._internal_utils import unicode_is_ascii


@pytest.mark.parametrize("text", ["", "hello", "abc123!@#", "\x00\x7f"])
def test_unicode_is_ascii_true(text):
    assert unicode_is_ascii(text) is True


@pytest.mark.parametrize("text", ["café", "日本語", "€", "😀"])
def test_unicode_is_ascii_false(text):
    assert unicode_is_ascii(text) is False


@pytest.mark.parametrize("bad", [b"bytes", 123, None])
def test_unicode_is_ascii_non_str_raises_assertion_error(bad):
    with pytest.raises(AssertionError):
        unicode_is_ascii(bad)
