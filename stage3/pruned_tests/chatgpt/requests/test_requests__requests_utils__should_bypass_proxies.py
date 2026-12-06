import os
import socket
from unittest.mock import patch

import pytest

from requests.utils import should_bypass_proxies


def test_bypasses_url_without_hostname():
    assert should_bypass_proxies("file:///path/to/file", None) is True














def test_does_not_bypass_unrelated_domain():
    with patch("requests.utils.proxy_bypass", return_value=False):
        assert should_bypass_proxies("http://example.org", "example.com") is False




def test_bypasses_url_when_hostname_and_port_match():
    assert should_bypass_proxies("http://example.com:8080", "example.com:8080") is True




def test_bypasses_url_when_domain_suffix_matches_with_port():
    assert should_bypass_proxies("http://api.example.com:8080", "example.com") is True


def test_does_not_bypass_url_when_port_does_not_match():
    with patch("requests.utils.proxy_bypass", return_value=False):
        assert should_bypass_proxies("http://example.com:8080", "example.com:9090") is False
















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


























