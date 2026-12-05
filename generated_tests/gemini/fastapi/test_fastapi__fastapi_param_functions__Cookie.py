from fastapi.param_functions import Cookie
from fastapi.params import Cookie as ParamCookie
import pytest


def test_cookie_default_instance():
    cookie_param = Cookie()
    assert isinstance(cookie_param, ParamCookie)


def test_cookie_with_default_value():
    cookie_param = Cookie(default="some_default")
    assert isinstance(cookie_param, ParamCookie)
    assert cookie_param.default == "some_default"


def test_cookie_with_default_factory():
    cookie_param = Cookie(default_factory=list)
    assert isinstance(cookie_param, ParamCookie)
    assert cookie_param.default_factory is list


def test_cookie_with_alias_and_metadata():
    cookie_param = Cookie(
        alias="session_id",
        title="Session ID",
        description="The session identifier stored in cookies",
        min_length=10,
        max_length=50,
        include_in_schema=True,
    )
    assert isinstance(cookie_param, ParamCookie)
    assert cookie_param.alias == "session_id"
    assert cookie_param.title == "Session ID"
    assert cookie_param.description == "The session identifier stored in cookies"
    assert cookie_param.min_length == 10
    assert cookie_param.max_length == 50
    assert cookie_param.include_in_schema is True


def test_cookie_with_numeric_constraints():
    cookie_param = Cookie(gt=0, le=100, multiple_of=5)
    assert isinstance(cookie_param, ParamCookie)
    assert cookie_param.gt == 0
    assert cookie_param.le == 100
    assert cookie_param.multiple_of == 5


def test_cookie_with_pattern():
    cookie_param = Cookie(pattern=r"^user_\d+$")
    assert isinstance(cookie_param, ParamCookie)
    assert cookie_param.pattern == r"^user_\d+$"


def test_cookie_with_deprecated_regex():
    # Testing backward compatibility for the deprecated regex parameter
    cookie_param = Cookie(regex=r"^[A-Z]+$")
    assert isinstance(cookie_param, ParamCookie)
    assert cookie_param.regex == r"^[A-Z]+$"


def test_cookie_with_examples():
    cookie_param = Cookie(
        examples=["cookie1", "cookie2"],
        openapi_examples={"example1": {"summary": "A test cookie", "value": "cookie1"}},
    )
    assert isinstance(cookie_param, ParamCookie)
    assert cookie_param.examples == ["cookie1", "cookie2"]
    assert "example1" in cookie_param.openapi_examples
