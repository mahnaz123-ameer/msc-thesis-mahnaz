import pytest

import httpx
from httpx._urlparse import urlparse


def test_full_url():
    p = urlparse("https://user:pass@example.com:8080/path?q=1#frag")
    assert p.scheme == "https"
    assert p.userinfo == "user:pass"
    assert p.host == "example.com"
    assert p.port == 8080
    assert p.path == "/path"
    assert p.query == "q=1"
    assert p.fragment == "frag"


def test_empty_url():
    p = urlparse("")
    assert p.scheme == ""
    assert p.host == ""
    assert p.port is None
    assert p.path == ""
    assert p.query is None
    assert p.fragment is None


def test_default_port_normalized_away():
    assert urlparse("https://example.com:443/").port is None
    assert urlparse("http://example.com:80/").port is None


def test_scheme_and_host_lowercased():
    p = urlparse("HTTPS://EXAMPLE.COM/Path")
    assert p.scheme == "https"
    assert p.host == "example.com"
    assert p.path == "/Path"


def test_empty_query_and_fragment():
    p = urlparse("http://a.com/?#")
    assert p.query == ""
    assert p.fragment == ""


def test_path_normalized_for_absolute():
    assert urlparse("http://a.com/a/./b/../c").path == "/a/c"


def test_relative_path_not_normalized():
    assert urlparse("a/./b").path == "a/./b"


def test_path_percent_encoded():
    assert urlparse("http://a.com/hello world").path == "/hello%20world"


def test_query_encoding():
    assert urlparse("http://a.com/?a=b c").query == "a=b%20c"


def test_ipv6_host():
    p = urlparse("http://[::1]:8000/")
    assert p.host == "::1"
    assert p.port == 8000


def test_idna_host():
    assert urlparse("http://münchen.de/").host == "xn--mnchen-3ya.de"


def test_kwargs_override_components():
    p = urlparse("http://a.com/x", scheme="https", host="b.com", path="/y")
    assert p.scheme == "https"
    assert p.host == "b.com"
    assert p.path == "/y"


def test_port_int_kwarg():
    assert urlparse("http://a.com/", port=8080).port == 8080


def test_netloc_kwarg():
    p = urlparse("http://a.com/", netloc="b.com:9000")
    assert p.host == "b.com"
    assert p.port == 9000


def test_username_password_kwargs():
    p = urlparse("http://a.com/", username="us er", password="p@ss")
    assert p.userinfo == "us%20er:p%40ss"


def test_username_only_kwarg():
    assert urlparse("http://a.com/", username="bob").userinfo == "bob"


def test_raw_path_kwarg():
    p = urlparse("http://a.com/", raw_path="/p?x=1")
    assert p.path == "/p"
    assert p.query == "x=1"


def test_raw_path_without_query():
    p = urlparse("http://a.com/?old=1", raw_path="/p")
    assert p.path == "/p"
    assert p.query is None


def test_ipv6_host_kwarg_bracketed():
    assert urlparse("http://a.com/", host="::1").host == "::1"


def test_url_too_long():
    with pytest.raises(httpx.InvalidURL, match="URL too long"):
        urlparse("http://a.com/" + "a" * 70000)


def test_control_character_rejected():
    with pytest.raises(httpx.InvalidURL, match="non-printable"):
        urlparse("http://a.com/\npath")


def test_control_character_in_component_rejected():
    with pytest.raises(httpx.InvalidURL, match="path component"):
        urlparse("http://a.com/", path="/a\tb")


def test_invalid_component_regex():
    with pytest.raises(httpx.InvalidURL, match="Invalid URL component 'scheme'"):
        urlparse("http://a.com/", scheme="ht tp")


def test_invalid_port():
    with pytest.raises(httpx.InvalidURL):
        urlparse("http://a.com:abc/")


def test_invalid_ipv4():
    with pytest.raises(httpx.InvalidURL):
        urlparse("http://999.0.0.1/")


def test_absolute_url_path_without_slash():
    with pytest.raises(httpx.InvalidURL):
        urlparse("http://a.com/", path="nope")


def test_relative_path_starting_with_double_slash_via_kwarg():
    with pytest.raises(httpx.InvalidURL):
        urlparse("", path="//x")


def test_relative_path_starting_with_colon():
    with pytest.raises(httpx.InvalidURL):
        urlparse(":abc")


def test_unicode_path_is_encoded():
    assert urlparse("http://a.com/ü").path == "/%C3%BC"


def test_fragment_encoding():
    assert urlparse("http://a.com/#a b").fragment == "a%20b"
