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






