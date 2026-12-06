import pytest
from requests.utils import default_headers


def test_contains_expected_keys():
    headers = default_headers()
    for key in ("User-Agent", "Accept-Encoding", "Accept", "Connection"):
        assert key in headers


def test_exactly_four_headers():
    assert len(default_headers()) == 4


def test_accept_value():
    assert default_headers()["Accept"] == "*/*"


def test_connection_value():
    assert default_headers()["Connection"] == "keep-alive"


def test_user_agent_starts_with_python_requests():
    assert default_headers()["User-Agent"].startswith("python-requests/")


def test_accept_encoding_includes_gzip_and_deflate():
    value = default_headers()["Accept-Encoding"]
    assert "gzip" in value
    assert "deflate" in value


def test_keys_are_case_insensitive():
    headers = default_headers()
    assert headers["user-agent"] == headers["User-Agent"]
    assert headers["ACCEPT"] == "*/*"
    assert "connection" in headers


def test_original_key_casing_preserved():
    assert set(default_headers().keys()) == {
        "User-Agent", "Accept-Encoding", "Accept", "Connection",
    }


def test_all_values_are_strings():
    assert all(isinstance(v, str) for v in default_headers().values())


def test_each_call_returns_new_object():
    a = default_headers()
    b = default_headers()
    assert a is not b
    assert a == b


def test_modifying_result_does_not_affect_future_calls():
    a = default_headers()
    a["Accept"] = "application/json"
    del a["Connection"]
    b = default_headers()
    assert b["Accept"] == "*/*"
    assert "Connection" in b


def test_missing_header_raises_key_error():
    with pytest.raises(KeyError):
        default_headers()["Authorization"]


def test_takes_no_arguments():
    with pytest.raises(TypeError):
        default_headers("x")
