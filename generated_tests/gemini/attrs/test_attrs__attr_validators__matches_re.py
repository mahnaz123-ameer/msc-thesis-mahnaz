import re
import pytest

from attr._make import attrib, attrs
from attr.validators import matches_re


def test_matches_re_default_fullmatch_behavior():
    @attrs
    class Code:
        value = attrib(validator=matches_re(r"[a-z]+"))

    obj = Code("abc")
    assert obj.value == "abc"

    with pytest.raises(ValueError):
        Code("abc123")

    with pytest.raises(ValueError):
        Code("")


def test_matches_re_with_flags_and_precompiled_pattern():
    @attrs
    class HexTag:
        tag = attrib(validator=matches_re(r"[0-9a-f]{4}", flags=re.IGNORECASE))

    compiled = re.compile(r"id-\d+")

    @attrs
    class Record:
        ident = attrib(validator=matches_re(compiled))

    assert HexTag("A1b2").tag == "A1b2"
    assert Record("id-42").ident == "id-42"

    with pytest.raises(ValueError):
        Record("prefix-id-42")


def test_matches_re_search_and_match_modes():
    @attrs
    class Searchable:
        text = attrib(validator=matches_re(r"\d+", func=re.search))

    @attrs
    class Prefixable:
        text = attrib(validator=matches_re(r"abc", func=re.match))

    assert Searchable("order #99 confirmed").text == "order #99 confirmed"
    assert Prefixable("abcdef").text == "abcdef"

    with pytest.raises(ValueError):
        Searchable("no digits here")

    with pytest.raises(ValueError):
        Prefixable("zzz-abcdef")


def test_matches_re_invalid_func_raises_value_error():
    with pytest.raises(ValueError, match="'func' must be one of"):
        matches_re(r"\w+", func=re.findall)


def test_matches_re_flags_with_compiled_pattern_raises_type_error():
    pattern = re.compile(r"\w+")

    with pytest.raises(TypeError, match="'flags' can only be used with a string pattern"):
        matches_re(pattern, flags=re.IGNORECASE)


def test_matches_re_invalid_regex_pattern_raises_error():
    with pytest.raises(re.error):
        matches_re(r"[unclosed")

    with pytest.raises(TypeError):
        matches_re(123)  # type: ignore[arg-type]
