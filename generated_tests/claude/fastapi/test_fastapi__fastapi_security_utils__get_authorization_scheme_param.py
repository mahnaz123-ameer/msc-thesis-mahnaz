import pytest

from fastapi.security.utils import get_authorization_scheme_param


def test_bearer_token():
    assert get_authorization_scheme_param("Bearer abc123") == ("Bearer", "abc123")


def test_basic_credentials():
    assert get_authorization_scheme_param("Basic dXNlcjpwYXNz") == ("Basic", "dXNlcjpwYXNz")


def test_none_returns_empty_strings():
    assert get_authorization_scheme_param(None) == ("", "")


def test_empty_string_returns_empty_strings():
    assert get_authorization_scheme_param("") == ("", "")


def test_scheme_only():
    assert get_authorization_scheme_param("Bearer") == ("Bearer", "")


def test_scheme_with_trailing_space():
    assert get_authorization_scheme_param("Bearer ") == ("Bearer", "")


def test_param_whitespace_is_stripped():
    assert get_authorization_scheme_param("Bearer    token   ") == ("Bearer", "token")


def test_param_with_internal_spaces_kept():
    assert get_authorization_scheme_param("Digest a=1, b=2") == ("Digest", "a=1, b=2")


def test_case_preserved():
    assert get_authorization_scheme_param("bEaReR Tok") == ("bEaReR", "Tok")


def test_leading_space_gives_empty_scheme():
    assert get_authorization_scheme_param(" Bearer token") == ("", "Bearer token")


def test_whitespace_only():
    assert get_authorization_scheme_param("   ") == ("", "")


def test_tab_separator_not_split():
    assert get_authorization_scheme_param("Bearer\ttoken") == ("Bearer\ttoken", "")


def test_returns_tuple_of_two_strings():
    result = get_authorization_scheme_param("Bearer x")
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert all(isinstance(part, str) for part in result)


def test_bytes_input_raises():
    with pytest.raises(TypeError):
        get_authorization_scheme_param(b"Bearer token")


def test_int_input_raises():
    with pytest.raises(AttributeError):
        get_authorization_scheme_param(123)
