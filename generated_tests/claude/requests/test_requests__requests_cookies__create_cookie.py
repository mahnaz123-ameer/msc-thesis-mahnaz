from http.cookiejar import Cookie

import pytest
from requests.cookies import create_cookie


def test_returns_cookie_instance():
    assert isinstance(create_cookie("a", "b"), Cookie)


def test_name_and_value_set():
    c = create_cookie("session", "abc123")
    assert c.name == "session"
    assert c.value == "abc123"


def test_defaults():
    c = create_cookie("a", "b")
    assert c.version == 0
    assert c.port is None
    assert c.domain == ""
    assert c.path == "/"
    assert c.secure is False
    assert c.expires is None
    assert c.discard is True
    assert c.comment is None
    assert c.comment_url is None
    assert c.rfc2109 is False


def test_default_specified_flags():
    c = create_cookie("a", "b")
    assert c.port_specified is False
    assert c.domain_specified is False
    assert c.domain_initial_dot is False
    assert c.path_specified is True


def test_default_rest_contains_httponly():
    c = create_cookie("a", "b")
    assert c.has_nonstandard_attr("HttpOnly")
    assert c.get_nonstandard_attr("HttpOnly") is None


def test_custom_domain_sets_domain_specified():
    c = create_cookie("a", "b", domain="example.com")
    assert c.domain == "example.com"
    assert c.domain_specified is True
    assert c.domain_initial_dot is False


def test_domain_with_leading_dot():
    c = create_cookie("a", "b", domain=".example.com")
    assert c.domain_initial_dot is True
    assert c.domain_specified is True


def test_custom_port_sets_port_specified():
    c = create_cookie("a", "b", port="8080")
    assert c.port == "8080"
    assert c.port_specified is True


def test_empty_path_not_specified():
    c = create_cookie("a", "b", path="")
    assert c.path == ""
    assert c.path_specified is False


def test_custom_path():
    c = create_cookie("a", "b", path="/api")
    assert c.path == "/api"
    assert c.path_specified is True


def test_secure_and_expires():
    c = create_cookie("a", "b", secure=True, expires=2000000000)
    assert c.secure is True
    assert c.expires == 2000000000


def test_custom_rest():
    c = create_cookie("a", "b", rest={"SameSite": "Lax"})
    assert c.get_nonstandard_attr("SameSite") == "Lax"
    assert not c.has_nonstandard_attr("HttpOnly")


def test_other_overrides():
    c = create_cookie(
        "a", "b", version=1, discard=False, comment="hi",
        comment_url="http://x", rfc2109=True,
    )
    assert c.version == 1
    assert c.discard is False
    assert c.comment == "hi"
    assert c.comment_url == "http://x"
    assert c.rfc2109 is True


def test_empty_name_and_value():
    c = create_cookie("", "")
    assert c.name == ""
    assert c.value == ""


def test_none_value_allowed():
    assert create_cookie("a", None).value is None


def test_unexpected_kwarg_raises_type_error():
    with pytest.raises(TypeError) as exc:
        create_cookie("a", "b", bogus=1)
    assert "bogus" in str(exc.value)


def test_multiple_unexpected_kwargs_raise_type_error():
    with pytest.raises(TypeError) as exc:
        create_cookie("a", "b", foo=1, bar=2)
    assert "unexpected keyword arguments" in str(exc.value)


def test_cannot_pass_derived_flag_as_kwarg():
    with pytest.raises(TypeError):
        create_cookie("a", "b", domain_specified=True)


def test_none_domain_raises_attribute_error():
    with pytest.raises(AttributeError):
        create_cookie("a", "b", domain=None)


def test_missing_value_raises_type_error():
    with pytest.raises(TypeError):
        create_cookie("a")
