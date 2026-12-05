import re

import pytest

import attr

from attr.validators import matches_re


# ---------- Helpers ----------

@attr.s
class FakeAttr:
    name = attr.ib(default="x")


ATTR = FakeAttr()


def check(validator, value):
    """Run validator; return None on success."""
    return validator(None, ATTR, value)


# ---------- Default (fullmatch) ----------

def test_fullmatch_accepts_exact_match():
    assert check(matches_re(r"\d+"), "12345") is None


def test_fullmatch_rejects_partial_match_at_start():
    with pytest.raises(ValueError):
        check(matches_re(r"\d+"), "123abc")


def test_fullmatch_rejects_partial_match_in_middle():
    with pytest.raises(ValueError):
        check(matches_re(r"\d+"), "a1b")


def test_fullmatch_rejects_no_match():
    with pytest.raises(ValueError):
        check(matches_re(r"[a-z]+"), "123")


def test_default_func_is_fullmatch():
    v = matches_re(r"ab")
    assert v.match_func == v.pattern.fullmatch


def test_explicit_fullmatch_func():
    v = matches_re(r"ab", func=re.fullmatch)
    assert v.match_func == v.pattern.fullmatch
    check(v, "ab")
    with pytest.raises(ValueError):
        check(v, "abc")


def test_explicit_none_func_is_fullmatch():
    v = matches_re(r"ab", func=None)
    assert v.match_func == v.pattern.fullmatch


# ---------- re.match ----------

def test_match_accepts_prefix_match():
    check(matches_re(r"\d+", func=re.match), "123abc")


def test_match_rejects_non_prefix():
    with pytest.raises(ValueError):
        check(matches_re(r"\d+", func=re.match), "abc123")


def test_match_uses_pattern_match():
    v = matches_re(r"a", func=re.match)
    assert v.match_func == v.pattern.match


# ---------- re.search ----------

def test_search_accepts_match_anywhere():
    check(matches_re(r"\d+", func=re.search), "abc123def")


def test_search_rejects_when_absent():
    with pytest.raises(ValueError):
        check(matches_re(r"\d+", func=re.search), "abcdef")


def test_search_uses_pattern_search():
    v = matches_re(r"a", func=re.search)
    assert v.match_func == v.pattern.search


# ---------- Flags ----------

def test_ignorecase_flag():
    v = matches_re(r"abc", flags=re.IGNORECASE)
    check(v, "ABC")
    assert v.pattern.flags & re.IGNORECASE


def test_without_flag_is_case_sensitive():
    with pytest.raises(ValueError):
        check(matches_re(r"abc"), "ABC")


def test_flags_positional_argument():
    check(matches_re(r"abc", re.I), "AbC")


def test_combined_flags():
    v = matches_re(r"a.b", flags=re.IGNORECASE | re.DOTALL)
    check(v, "A\nB")


def test_verbose_flag():
    v = matches_re(r"""
        \d{3}   # area
        -
        \d{4}   # number
    """, flags=re.VERBOSE)
    check(v, "555-1234")


def test_multiline_flag_with_search():
    v = matches_re(r"^b", flags=re.MULTILINE, func=re.search)
    check(v, "a\nb")


# ---------- Precompiled patterns ----------

def test_compiled_pattern_is_used_as_is():
    p = re.compile(r"\w+")
    v = matches_re(p)
    assert v.pattern is p
    check(v, "word")


def test_compiled_pattern_keeps_its_own_flags():
    p = re.compile(r"abc", re.IGNORECASE)
    check(matches_re(p), "ABC")


def test_compiled_pattern_with_flags_raises_type_error():
    with pytest.raises(TypeError, match="'flags' can only be used with a string pattern"):
        matches_re(re.compile(r"a"), flags=re.I)


def test_compiled_pattern_with_zero_flags_is_ok():
    v = matches_re(re.compile(r"a"), flags=0)
    check(v, "a")


def test_compiled_pattern_with_search():
    v = matches_re(re.compile(r"\d"), func=re.search)
    check(v, "x1y")


def test_string_pattern_is_compiled():
    v = matches_re(r"a+")
    assert isinstance(v.pattern, re.Pattern)
    assert v.pattern.pattern == "a+"


def test_bytes_pattern():
    v = matches_re(rb"\d+")
    check(v, b"123")
    with pytest.raises(ValueError):
        check(v, b"abc")


# ---------- Edge cases ----------

def test_empty_pattern_matches_only_empty_string_with_fullmatch():
    v = matches_re(r"")
    check(v, "")
    with pytest.raises(ValueError):
        check(v, "a")


def test_empty_pattern_with_search_matches_anything():
    check(matches_re(r"", func=re.search), "anything")


def test_empty_string_against_nonempty_pattern():
    with pytest.raises(ValueError):
        check(matches_re(r"a"), "")


def test_optional_pattern_accepts_empty_string():
    check(matches_re(r"a*"), "")


def test_empty_match_counts_as_success_with_search():
    # An empty match object is still truthy, so this passes.
    check(matches_re(r"x*", func=re.search), "abc")


def test_unicode_values():
    check(matches_re(r"\w+"), "grüße")


def test_special_characters_escaped():
    check(matches_re(re.escape("a.b*c")), "a.b*c")
    with pytest.raises(ValueError):
        check(matches_re(re.escape("a.b*c")), "aXbbc")


def test_validator_is_reusable():
    v = matches_re(r"\d")
    check(v, "1")
    check(v, "2")
    with pytest.raises(ValueError):
        check(v, "x")


# ---------- Error details ----------

def test_error_message_contents():
    with pytest.raises(ValueError) as info:
        matches_re(r"\d+")(None, FakeAttr("code"), "abc")
    msg = info.value.args[0]
    assert msg == r"'code' must match regex '\\d+' ('abc' doesn't)"


def test_error_args_contain_attr_pattern_and_value():
    v = matches_re(r"\d+")
    at = FakeAttr("code")
    with pytest.raises(ValueError) as info:
        v(None, at, "abc")
    _, got_attr, got_pattern, got_value = info.value.args
    assert got_attr is at
    assert got_pattern is v.pattern
    assert got_value == "abc"


def test_repr():
    v = matches_re(r"abc")
    assert repr(v) == "<matches_re validator for pattern re.compile('abc')>"


def test_repr_with_flags():
    assert "IGNORECASE" in repr(matches_re(r"abc", flags=re.I))


# ---------- Integration with attrs ----------

def test_attrs_class_validation():
    @attr.s
    class User:
        email = attr.ib(validator=matches_re(r"[^@]+@[^@]+\.\w+"))

    assert User("a@b.com").email == "a@b.com"
    with pytest.raises(ValueError, match="'email' must match regex"):
        User("not-an-email")


def test_define_validates_on_setattr():
    @attr.define
    class C:
        code: str = attr.field(validator=matches_re(r"[A-Z]{3}"))

    c = C("ABC")
    with pytest.raises(ValueError):
        c.code = "abc"
    assert c.code == "ABC"


def test_combined_with_optional_validator():
    @attr.s
    class C:
        x = attr.ib(default=None, validator=attr.validators.optional(matches_re(r"\d+")))

    assert C().x is None
    assert C("12").x == "12"
    with pytest.raises(ValueError):
        C("a")


# ---------- Invalid inputs ----------

@pytest.mark.parametrize("func", [re.findall, re.sub, re.split, len, str.startswith, "fullmatch"])
def test_invalid_func_raises_value_error(func):
    with pytest.raises(ValueError, match="'func' must be one of"):
        matches_re(r"a", func=func)


def test_invalid_func_message_lists_valid_options():
    with pytest.raises(ValueError) as info:
        matches_re(r"a", func=re.findall)
    assert str(info.value) == "'func' must be one of None, fullmatch, match, search."


def test_func_checked_before_pattern_compiled():
    with pytest.raises(ValueError, match="'func'"):
        matches_re(r"(", func=re.findall)


def test_invalid_regex_raises_re_error():
    with pytest.raises(re.error):
        matches_re(r"(unclosed")


def test_non_string_regex_raises_type_error():
    with pytest.raises(TypeError):
        matches_re(123)


def test_none_regex_raises_type_error():
    with pytest.raises(TypeError):
        matches_re(None)


def test_invalid_flags_type_raises_type_error():
    with pytest.raises(TypeError):
        matches_re(r"a", flags="i")


def test_non_string_value_raises_type_error():
    with pytest.raises(TypeError):
        check(matches_re(r"\d+"), 123)


def test_none_value_raises_type_error():
    with pytest.raises(TypeError):
        check(matches_re(r"\d+"), None)


def test_bytes_value_against_str_pattern_raises_type_error():
    with pytest.raises(TypeError):
        check(matches_re(r"\d+"), b"123")


def test_validator_is_immutable():
    v = matches_re(r"a")
    with pytest.raises(attr.exceptions.FrozenInstanceError):
        v.pattern = re.compile("b")


# ---------- Parametrized table ----------

@pytest.mark.parametrize(
    "func, value, ok",
    [
        (None, "abc", True),
        (None, "abcd", False),
        (None, "xabc", False),
        (re.match, "abcd", True),
        (re.match, "xabc", False),
        (re.search, "xabcx", True),
        (re.search, "xyz", False),
    ],
)
def test_func_table(func, value, ok):
    v = matches_re(r"abc", func=func)
    if ok:
        check(v, value)
    else:
        with pytest.raises(ValueError):
            check(v, value)
