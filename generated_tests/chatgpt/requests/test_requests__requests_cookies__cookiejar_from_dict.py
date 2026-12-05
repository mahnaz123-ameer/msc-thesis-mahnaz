from requests.cookies import cookiejar_from_dict

import pytest
from http.cookiejar import CookieJar


def test_cookiejar_from_dict_with_multiple_cookies():
    jar = cookiejar_from_dict({"session": "abc123", "user": "alice"})

    assert isinstance(jar, CookieJar)
    assert jar.get("session") == "abc123"
    assert jar.get("user") == "alice"


def test_cookiejar_from_dict_with_empty_dictionary():
    jar = cookiejar_from_dict({})

    assert isinstance(jar, CookieJar)
    assert len(jar) == 0


def test_cookiejar_from_dict_with_none():
    jar = cookiejar_from_dict(None)

    assert isinstance(jar, CookieJar)
    assert len(jar) == 0


def test_cookiejar_from_dict_with_single_cookie():
    jar = cookiejar_from_dict({"token": "xyz"})

    assert jar.get("token") == "xyz"
    assert len(jar) == 1


def test_cookiejar_from_dict_preserves_cookie_values():
    cookies = {
        "empty": "",
        "number": "123",
        "special": "a=b;c=d",
        "unicode": "café",
    }

    jar = cookiejar_from_dict(cookies)

    for name, value in cookies.items():
        assert jar.get(name) == value


def test_cookiejar_from_dict_with_overwrite_true():
    jar = cookiejar_from_dict({"session": "old"})
    updated = cookiejar_from_dict(
        {"session": "new"},
        cookiejar=jar,
        overwrite=True,
    )

    assert updated is jar
    assert jar.get("session") == "new"


def test_cookiejar_from_dict_with_overwrite_false():
    jar = cookiejar_from_dict({"session": "old"})
    updated = cookiejar_from_dict(
        {"session": "new", "user": "alice"},
        cookiejar=jar,
        overwrite=False,
    )

    assert updated is jar
    assert jar.get("session") == "old"
    assert jar.get("user") == "alice"


def test_cookiejar_from_dict_adds_new_cookies_to_existing_jar():
    jar = cookiejar_from_dict({"first": "one"})
    updated = cookiejar_from_dict(
        {"second": "two"},
        cookiejar=jar,
    )

    assert updated is jar
    assert jar.get("first") == "one"
    assert jar.get("second") == "two"


def test_cookiejar_from_dict_overwrite_true_is_default():
    jar = cookiejar_from_dict({"session": "old"})
    updated = cookiejar_from_dict({"session": "new"}, cookiejar=jar)

    assert updated is jar
    assert jar.get("session") == "new"


def test_cookiejar_from_dict_does_not_modify_original_when_creating_new_jar():
    cookies = {"session": "abc"}
    jar = cookiejar_from_dict(cookies)

    assert jar.get("session") == "abc"
    assert cookies == {"session": "abc"}


def test_cookiejar_from_dict_with_cookie_names_containing_special_characters():
    cookies = {
        "session_id": "123",
        "user.name": "alice",
        "x-test": "value",
    }

    jar = cookiejar_from_dict(cookies)

    for name, value in cookies.items():
        assert jar.get(name) == value


def test_cookiejar_from_dict_with_non_string_values():
    jar = cookiejar_from_dict({"count": 123, "enabled": True})

    assert jar.get("count") == 123
    assert jar.get("enabled") is True


def test_cookiejar_from_dict_with_non_string_cookie_name():
    with pytest.raises((TypeError, AttributeError)):
        cookiejar_from_dict({1: "value"})


def test_cookiejar_from_dict_with_list_argument():
    with pytest.raises((TypeError, AttributeError)):
        cookiejar_from_dict([("session", "abc")])


def test_cookiejar_from_dict_with_string_argument():
    with pytest.raises((TypeError, AttributeError)):
        cookiejar_from_dict("session=abc")


def test_cookiejar_from_dict_with_invalid_cookiejar_argument():
    with pytest.raises((TypeError, AttributeError)):
        cookiejar_from_dict({"session": "abc"}, cookiejar={})


def test_cookiejar_from_dict_with_non_boolean_overwrite():
    jar = cookiejar_from_dict({"session": "old"})

    updated = cookiejar_from_dict(
        {"session": "new"},
        cookiejar=jar,
        overwrite=0,
    )

    assert updated is jar
    assert jar.get("session") == "old"


def test_cookiejar_from_dict_does_not_duplicate_cookie_names():
    jar = cookiejar_from_dict({"session": "old"})
    cookiejar_from_dict(
        {"session": "new"},
        cookiejar=jar,
        overwrite=True,
    )

    assert len([cookie for cookie in jar if cookie.name == "session"]) == 1
    assert jar.get("session") == "new"


def test_cookiejar_from_dict_with_multiple_existing_cookies_and_overwrite_false():
    jar = cookiejar_from_dict({"a": "1", "b": "2"})
    cookiejar_from_dict(
        {"a": "updated", "b": "updated", "c": "3"},
        cookiejar=jar,
        overwrite=False,
    )

    assert jar.get("a") == "1"
    assert jar.get("b") == "2"
    assert jar.get("c") == "3"


def test_cookiejar_from_dict_with_none_and_existing_cookiejar():
    jar = cookiejar_from_dict({"session": "abc"})
    updated = cookiejar_from_dict(None, cookiejar=jar)

    assert updated is jar
    assert jar.get("session") == "abc"


def test_cookiejar_from_dict_with_empty_dictionary_and_existing_cookiejar():
    jar = cookiejar_from_dict({"session": "abc"})
    updated = cookiejar_from_dict({}, cookiejar=jar)

    assert updated is jar
    assert jar.get("session") == "abc"
