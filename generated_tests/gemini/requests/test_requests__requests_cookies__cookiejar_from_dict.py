from http.cookiejar import Cookie, CookieJar
import pytest

from requests.cookies import RequestsCookieJar, cookiejar_from_dict


def test_cookiejar_from_dict_creates_new_jar_with_cookies():
    jar = cookiejar_from_dict({"session_id": "abc123", "theme": "dark"})

    assert isinstance(jar, RequestsCookieJar)
    assert jar["session_id"] == "abc123"
    assert jar["theme"] == "dark"


def test_cookiejar_from_dict_updates_existing_jar_respecting_overwrite():
    existing = RequestsCookieJar()
    existing.set("keep", "original")
    existing.set("replace_me", "old")

    jar_no_overwrite = cookiejar_from_dict(
        {"replace_me": "new", "added": "val"},
        cookiejar=existing,
        overwrite=False,
    )
    assert jar_no_overwrite is existing
    assert jar_no_overwrite["replace_me"] == "old"
    assert jar_no_overwrite["added"] == "val"

    jar_with_overwrite = cookiejar_from_dict(
        {"replace_me": "new"},
        cookiejar=existing,
        overwrite=True,
    )
    assert jar_with_overwrite["replace_me"] == "new"


def test_cookiejar_from_dict_accepts_standard_cookiejar():
    std_jar = CookieJar()
    result = cookiejar_from_dict({"k": "v"}, cookiejar=std_jar)

    assert result is std_jar
    assert any(c.name == "k" and c.value == "v" for c in result)


def test_cookiejar_from_dict_empty_and_none_dict_edge_cases():
    empty_jar = cookiejar_from_dict({})
    assert isinstance(empty_jar, RequestsCookieJar)
    assert len(empty_jar) == 0

    none_jar = cookiejar_from_dict(None)
    assert isinstance(none_jar, RequestsCookieJar)
    assert len(none_jar) == 0

    existing = RequestsCookieJar()
    existing.set("existing_key", "existing_val")
    unchanged = cookiejar_from_dict(None, cookiejar=existing)
    assert unchanged is existing
    assert unchanged["existing_key"] == "existing_val"


def test_cookiejar_from_dict_non_string_values_edge_case():
    jar = cookiejar_from_dict({"num": 42, "flag": True})  # type: ignore[dict-item]
    assert isinstance(jar, RequestsCookieJar)
    assert len(jar) == 2


def test_cookiejar_from_dict_invalid_inputs_raise_expected_exceptions():
    with pytest.raises(AttributeError):
        cookiejar_from_dict(["not", "a", "dict"])  # type: ignore[arg-type]

    with pytest.raises(AttributeError):
        cookiejar_from_dict({"a": "b"}, cookiejar="not-a-jar")  # type: ignore[arg-type]
