import pytest
from fastapi._compat.v2 import normalize_name


def test_normalize_name_normal_cases():
    assert normalize_name("hello_world") == "hello_world"
    assert normalize_name("user-name.123") == "user-name.123"
    assert normalize_name("ABC123xyz") == "ABC123xyz"


def test_normalize_name_special_characters():
    assert normalize_name("hello world") == "hello_world"
    assert normalize_name("foo/bar\\baz") == "foo_bar_baz"
    assert normalize_name("a@b#c$d%e") == "a_b_c_d_e"
    assert normalize_name("test.name@domain.com") == "test.name_domain.com"


def test_normalize_name_edge_cases():
    assert normalize_name("") == ""
    assert normalize_name("...") == "..."
    assert normalize_name("---") == "---"
    assert normalize_name("___") == "___"
    assert normalize_name("   ") == "___"


def test_normalize_name_unicode():
    assert normalize_name("café") == "caf_"
    assert normalize_name("🚀") == "_"
    assert normalize_name("test_ñ_name") == "test___name"
