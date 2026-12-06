import pytest

from fastapi.security.utils import get_authorization_scheme_param


def test_bearer_token():
    assert get_authorization_scheme_param("Bearer abc123") == ("Bearer", "abc123")




def test_none_returns_empty_strings():
    assert get_authorization_scheme_param(None) == ("", "")


def test_empty_string_returns_empty_strings():
    assert get_authorization_scheme_param("") == ("", "")


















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
