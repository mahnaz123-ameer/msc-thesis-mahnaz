# The supplied snippet is only a type overload. These tests target the runtime
# behaviour of requests.cookies.cookiejar_from_dict.
from http.cookiejar import CookieJar

import pytest

from requests.cookies import cookiejar_from_dict


def values_by_name(jar):
    return {cookie.name: cookie.value for cookie in jar}


def test_creates_requests_cookie_jar():
    jar = cookiejar_from_dict({"a": "1"})
    assert isinstance(jar, CookieJar)
    assert type(jar).__name__ == "RequestsCookieJar"


def test_adds_multiple_cookies():
    jar = cookiejar_from_dict({"a": "1", "b": "2"})
    assert values_by_name(jar) == {"a": "1", "b": "2"}


def test_new_cookie_has_default_domain_and_path():
    cookie = next(iter(cookiejar_from_dict({"a": "1"})))
    assert cookie.domain == ""
    assert cookie.path == "/"
    assert cookie.secure is False


def test_none_dict_returns_empty_jar():
    assert list(cookiejar_from_dict(None)) == []


def test_empty_dict_returns_empty_jar():
    assert list(cookiejar_from_dict({})) == []


def test_each_call_creates_new_jar():
    assert cookiejar_from_dict(None) is not cookiejar_from_dict(None)


def test_existing_jar_is_returned():
    jar = CookieJar()
    result = cookiejar_from_dict({"a": "1"}, jar)
    assert result is jar
    assert values_by_name(jar) == {"a": "1"}


def test_none_dict_leaves_existing_jar_unchanged():
    jar = cookiejar_from_dict({"a": "1"})
    result = cookiejar_from_dict(None, jar)
    assert result is jar
    assert values_by_name(jar) == {"a": "1"}


def test_new_cookie_is_added_to_existing_cookies():
    jar = cookiejar_from_dict({"a": "1"})
    cookiejar_from_dict({"b": "2"}, jar)
    assert values_by_name(jar) == {"a": "1", "b": "2"}


def test_existing_cookie_is_overwritten_by_default():
    jar = cookiejar_from_dict({"a": "old"})
    cookiejar_from_dict({"a": "new"}, jar)
    assert values_by_name(jar) == {"a": "new"}
    assert len(list(jar)) == 1


def test_overwrite_false_preserves_existing_cookie():
    jar = cookiejar_from_dict({"a": "old"})
    cookiejar_from_dict({"a": "new", "b": "2"}, jar, overwrite=False)
    assert values_by_name(jar) == {"a": "old", "b": "2"}


def test_overwrite_false_adds_to_new_jar():
    jar = cookiejar_from_dict({"a": "1"}, overwrite=False)
    assert values_by_name(jar) == {"a": "1"}


def test_empty_string_value():
    jar = cookiejar_from_dict({"a": ""})
    assert values_by_name(jar) == {"a": ""}


def test_special_characters_are_preserved():
    data = {"name-with.symbols": "a b;=&é"}
    assert values_by_name(cookiejar_from_dict(data)) == data


def test_input_dict_is_not_mutated():
    data = {"a": "1"}
    cookiejar_from_dict(data)
    assert data == {"a": "1"}


def test_integer_cookie_dict_raises_type_error():
    with pytest.raises(TypeError):
        cookiejar_from_dict(5)


def test_list_of_names_raises_type_error():
    with pytest.raises(TypeError):
        cookiejar_from_dict(["a"])


def test_non_iterable_cookie_jar_raises_type_error():
    with pytest.raises(TypeError):
        cookiejar_from_dict({"a": "1"}, object())


def test_unexpected_argument_raises_type_error():
    with pytest.raises(TypeError):
        cookiejar_from_dict({}, unexpected=True)
