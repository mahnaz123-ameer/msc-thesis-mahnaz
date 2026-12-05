from fastapi.security.utils import get_authorization_scheme_param
import pytest


def test_get_authorization_scheme_param_normal():
    header = "Bearer secrettoken123"
    scheme, param = get_authorization_scheme_param(header)
    assert scheme == "Bearer"
    assert param == "secrettoken123"


def test_get_authorization_scheme_param_none():
    scheme, param = get_authorization_scheme_param(None)
    assert scheme == ""
    assert param == ""


def test_get_authorization_scheme_param_empty_string():
    scheme, param = get_authorization_scheme_param("")
    assert scheme == ""
    assert param == ""


def test_get_authorization_scheme_param_only_scheme():
    header = "Basic"
    scheme, param = get_authorization_scheme_param(header)
    assert scheme == "Basic"
    assert param == ""


def test_get_authorization_scheme_param_extra_whitespace():
    header = "Bearer   token_with_spaces   "
    scheme, param = get_authorization_scheme_param(header)
    assert scheme == "Bearer"
    assert param == "token_with_spaces"


def test_get_authorization_scheme_param_multiple_spaces_in_header():
    header = "ApiKey    my-api-key"
    scheme, param = get_authorization_scheme_param(header)
    assert scheme == "ApiKey"
    assert param == "my-api-key"


def test_get_authorization_scheme_param_malformed_leading_space():
    header = " Bearer token"
    scheme, param = get_authorization_scheme_param(header)
    assert scheme == ""
    assert param == "Bearer token"
