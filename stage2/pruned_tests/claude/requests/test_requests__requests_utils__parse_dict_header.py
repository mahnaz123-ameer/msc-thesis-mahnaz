import pytest
from requests.utils import parse_dict_header


def test_quoted_values():
    d = parse_dict_header('foo="is a fish", bar="as well"')
    assert type(d) is dict
    assert d == {"foo": "is a fish", "bar": "as well"}


def test_key_without_value():
    assert parse_dict_header("key_without_value") == {"key_without_value": None}


def test_unquoted_value():
    assert parse_dict_header("a=b") == {"a": "b"}


def test_mixed():
    d = parse_dict_header('realm="test", nonce=abc, stale')
    assert d == {"realm": "test", "nonce": "abc", "stale": None}


def test_empty_string():
    assert parse_dict_header("") == {}


def test_empty_quoted_value():
    assert parse_dict_header('a=""') == {"a": ""}


def test_value_with_equals():
    assert parse_dict_header("a=b=c") == {"a": "b=c"}


def test_quoted_value_containing_comma():
    assert parse_dict_header('a="x, y", b=z') == {"a": "x, y", "b": "z"}


def test_escaped_quote_in_value():
    assert parse_dict_header(r'a="say \"hi\""') == {"a": 'say "hi"'}


def test_empty_value_unquoted():
    assert parse_dict_header("a=") == {"a": ""}


def test_duplicate_keys_last_wins():
    assert parse_dict_header("a=1, a=2") == {"a": "2"}


def test_digest_auth_header():
    header = 'username="Mufasa", realm="testrealm@host.com", qop=auth, nc=00000001'
    d = parse_dict_header(header)
    assert d["username"] == "Mufasa"
    assert d["realm"] == "testrealm@host.com"
    assert d["qop"] == "auth"
    assert d["nc"] == "00000001"


def test_non_string_raises():
    with pytest.raises(TypeError):
        parse_dict_header(None)
