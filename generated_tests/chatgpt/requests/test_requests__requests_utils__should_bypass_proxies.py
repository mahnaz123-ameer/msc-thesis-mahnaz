import os
import socket
from unittest.mock import patch

import pytest

from requests.utils import should_bypass_proxies


def test_bypasses_url_without_hostname():
    assert should_bypass_proxies("file:///path/to/file", None) is True


def test_bypasses_url_with_empty_hostname():
    assert should_bypass_proxies("", None) is True


def test_bypasses_url_when_no_proxy_matches_exact_hostname():
    assert should_bypass_proxies("http://example.com", "example.com") is True


def test_does_not_bypass_url_when_no_proxy_does_not_match():
    with patch("requests.utils.proxy_bypass", return_value=False):
        assert should_bypass_proxies("http://example.com", "other.com") is False


def test_bypasses_url_when_no_proxy_matches_domain_suffix():
    assert should_bypass_proxies("http://www.example.com", "example.com") is True


def test_bypasses_url_when_no_proxy_has_leading_dot():
    assert should_bypass_proxies("http://www.example.com", ".example.com") is True


def test_bypasses_url_when_no_proxy_matches_subdomain():
    assert should_bypass_proxies("http://api.example.com", ".example.com") is True


def test_does_not_bypass_unrelated_domain():
    with patch("requests.utils.proxy_bypass", return_value=False):
        assert should_bypass_proxies("http://example.org", "example.com") is False


def test_does_not_match_partial_domain_suffix():
    with patch("requests.utils.proxy_bypass", return_value=False):
        assert should_bypass_proxies("http://notexample.com", "example.com") is False


def test_bypasses_url_when_hostname_and_port_match():
    assert should_bypass_proxies("http://example.com:8080", "example.com:8080") is True


def test_bypasses_url_when_hostname_matches_without_port():
    assert should_bypass_proxies("http://example.com:8080", "example.com") is True


def test_bypasses_url_when_domain_suffix_matches_with_port():
    assert should_bypass_proxies("http://api.example.com:8080", "example.com") is True


def test_does_not_bypass_url_when_port_does_not_match():
    with patch("requests.utils.proxy_bypass", return_value=False):
        assert should_bypass_proxies("http://example.com:8080", "example.com:9090") is False


def test_bypasses_url_with_multiple_no_proxy_entries():
    assert should_bypass_proxies(
        "http://api.example.com",
        "localhost,example.com,internal.local",
    ) is True


def test_bypasses_url_when_one_entry_matches_among_non_matching_entries():
    assert should_bypass_proxies(
        "http://example.com",
        "other.com,another.com,example.com",
    ) is True


def test_does_not_bypass_when_no_entries_match():
    with patch("requests.utils.proxy_bypass", return_value=False):
        assert should_bypass_proxies(
            "http://example.com",
            "localhost,internal.local,other.com",
        ) is False


def test_ignores_empty_no_proxy_entries():
    with patch("requests.utils.proxy_bypass", return_value=False):
        assert should_bypass_proxies("http://example.com", ",,,") is False


def test_removes_spaces_from_no_proxy_entries():
    assert should_bypass_proxies(
        "http://example.com",
        " localhost, example.com , internal.local ",
    ) is True


def test_bypasses_localhost():
    assert should_bypass_proxies("http://localhost", "localhost") is True


def test_bypasses_localhost_with_port():
    assert should_bypass_proxies("http://localhost:8000", "localhost:8000") is True


def test_bypasses_ipv4_address_exact_match():
    assert should_bypass_proxies("http://192.168.1.10", "192.168.1.10") is True


def test_does_not_bypass_ipv4_address_when_ip_does_not_match():
    with patch("requests.utils.proxy_bypass", return_value=False):
        assert should_bypass_proxies(
            "http://192.168.1.10",
            "192.168.1.20",
        ) is False


def test_bypasses_ipv4_address_with_matching_cidr():
    assert should_bypass_proxies(
        "http://192.168.1.10",
        "192.168.1.0/24",
    ) is True


def test_does_not_bypass_ipv4_address_with_non_matching_cidr():
    with patch("requests.utils.proxy_bypass", return_value=False):
        assert should_bypass_proxies(
            "http://192.168.1.10",
            "10.0.0.0/8",
        ) is False


def test_bypasses_ipv4_address_with_single_host_cidr():
    assert should_bypass_proxies(
        "http://192.168.1.10",
        "192.168.1.10/32",
    ) is True


def test_does_not_bypass_ipv4_address_with_invalid_cidr():
    with patch("requests.utils.proxy_bypass", return_value=False):
        assert should_bypass_proxies(
            "http://192.168.1.10",
            "192.168.1.0/invalid",
        ) is False


def test_bypasses_url_using_lowercase_no_proxy_environment_variable():
    with patch.dict(os.environ, {"no_proxy": "example.com", "NO_PROXY": "other.com"}):
        assert should_bypass_proxies("http://example.com", None) is True


def test_uses_uppercase_no_proxy_environment_variable_when_lowercase_missing():
    with patch.dict(os.environ, {"NO_PROXY": "example.com"}, clear=True):
        assert should_bypass_proxies("http://example.com", None) is True


def test_lowercase_no_proxy_environment_variable_takes_priority():
    with patch.dict(
        os.environ,
        {"no_proxy": "example.com", "NO_PROXY": "other.com"},
    ):
        assert should_bypass_proxies("http://other.com", None) is False


def test_explicit_no_proxy_argument_overrides_environment_variable():
    with patch.dict(os.environ, {"no_proxy": "other.com", "NO_PROXY": "other.com"}):
        assert should_bypass_proxies("http://example.com", "example.com") is True


def test_explicit_no_proxy_argument_prevents_environment_match():
    with patch.dict(os.environ, {"no_proxy": "example.com"}):
        with patch("requests.utils.proxy_bypass", return_value=False):
            assert should_bypass_proxies("http://example.com", "other.com") is False


def test_empty_no_proxy_argument_does_not_use_environment_variable():
    with patch.dict(os.environ, {"no_proxy": "example.com"}):
        with patch("requests.utils.proxy_bypass", return_value=False):
            assert should_bypass_proxies("http://example.com", "") is False


def test_none_no_proxy_uses_environment_variable():
    with patch.dict(os.environ, {"no_proxy": "example.com"}):
        assert should_bypass_proxies("http://example.com", None) is True


def test_returns_true_when_proxy_bypass_returns_true():
    with patch("requests.utils.proxy_bypass", return_value=True):
        assert should_bypass_proxies("http://example.com", None) is True


def test_returns_false_when_proxy_bypass_returns_false():
    with patch("requests.utils.proxy_bypass", return_value=False):
        assert should_bypass_proxies("http://example.com", None) is False


def test_returns_false_when_proxy_bypass_raises_type_error():
    with patch("requests.utils.proxy_bypass", side_effect=TypeError):
        assert should_bypass_proxies("http://example.com", None) is False


def test_returns_false_when_proxy_bypass_raises_socket_gaierror():
    with patch("requests.utils.proxy_bypass", side_effect=socket.gaierror):
        assert should_bypass_proxies("http://example.com", None) is False


def test_does_not_swallow_unexpected_proxy_bypass_exception():
    with patch("requests.utils.proxy_bypass", side_effect=ValueError):
        with pytest.raises(ValueError):
            should_bypass_proxies("http://example.com", None)


def test_proxy_bypass_receives_parsed_hostname():
    with patch("requests.utils.proxy_bypass", return_value=False) as mock_bypass:
        should_bypass_proxies("https://www.example.com:8443/path", None)

    mock_bypass.assert_called_once_with("www.example.com")


def test_proxy_bypass_is_not_called_when_hostname_is_none():
    with patch("requests.utils.proxy_bypass") as mock_bypass:
        assert should_bypass_proxies("file:///tmp/example.txt", None) is True

    mock_bypass.assert_not_called()


def test_proxy_bypass_is_not_called_when_no_proxy_matches():
    with patch("requests.utils.proxy_bypass") as mock_bypass:
        assert should_bypass_proxies("http://example.com", "example.com") is True

    mock_bypass.assert_not_called()


def test_restores_original_no_proxy_environment_variable():
    with patch.dict(os.environ, {"no_proxy": "original.com"}):
        with patch("requests.utils.proxy_bypass", return_value=False):
            should_bypass_proxies("http://example.com", "other.com")

        assert os.environ["no_proxy"] == "original.com"


def test_removes_no_proxy_environment_variable_after_call_when_initially_absent():
    with patch.dict(os.environ, {}, clear=True):
        with patch("requests.utils.proxy_bypass", return_value=False):
            should_bypass_proxies("http://example.com", "other.com")

        assert "no_proxy" not in os.environ


def test_handles_https_url():
    assert should_bypass_proxies("https://example.com", "example.com") is True


def test_handles_url_with_path_and_query():
    assert should_bypass_proxies(
        "http://example.com/path/to/resource?key=value",
        "example.com",
    ) is True


def test_handles_url_with_username_and_password():
    assert should_bypass_proxies(
        "http://user:password@example.com/path",
        "example.com",
    ) is True


def test_handles_url_with_ipv6_hostname():
    with patch("requests.utils.proxy_bypass", return_value=False):
        assert should_bypass_proxies("http://[::1]", "::1") is False


def test_invalid_url_without_hostname_bypasses_proxy():
    assert should_bypass_proxies("not-a-url", None) is True


def test_handles_url_with_query_only():
    assert should_bypass_proxies("http://example.com?query=value", "example.com") is True


def test_invalid_port_raises_value_error():
    with pytest.raises(ValueError):
        should_bypass_proxies("http://example.com:invalid", None)


def test_invalid_no_proxy_type_raises_attribute_error():
    with pytest.raises(AttributeError):
        should_bypass_proxies("http://example.com", 12345)


@pytest.mark.parametrize(
    "url,no_proxy",
    [
        ("http://example.com", "example.com"),
        ("http://api.example.com", "example.com"),
        ("http://localhost", "localhost"),
        ("http://192.168.1.1", "192.168.1.1"),
        ("https://example.org", "example.org"),
    ],
)
def test_matching_no_proxy_entries(url, no_proxy):
    assert should_bypass_proxies(url, no_proxy) is True


@pytest.mark.parametrize(
    "url,no_proxy",
    [
        ("http://example.com", "other.com"),
        ("http://api.example.com", "other.com"),
        ("http://localhost", "example.com"),
        ("http://192.168.1.1", "192.168.1.2"),
    ],
)
def test_non_matching_no_proxy_entries(url, no_proxy):
    with patch("requests.utils.proxy_bypass", return_value=False):
        assert should_bypass_proxies(url, no_proxy) is False
