import os
import socket

import pytest

from requests.utils import should_bypass_proxies


@pytest.fixture(autouse=True)
def isolated_proxy_settings(monkeypatch):
    for key in list(os.environ):
        if key.lower().endswith("_proxy"):
            monkeypatch.delenv(key)
    # The system lookup is platform dependent and may use DNS.
    monkeypatch.setattr("requests.utils.proxy_bypass", lambda host: False)


def test_no_proxy_not_defined_returns_false():
    assert should_bypass_proxies("http://example.com", None) is False


def test_empty_no_proxy_returns_false():
    assert should_bypass_proxies("http://example.com", "") is False


@pytest.mark.parametrize("url", ["file:///some/path", "example.com", "/path", ""])
def test_url_without_hostname_is_bypassed(url):
    assert should_bypass_proxies(url, None) is True


def test_exact_hostname_match():
    assert should_bypass_proxies("http://example.com", "example.com") is True


def test_uppercase_url_hostname_matches():
    assert should_bypass_proxies("http://EXAMPLE.COM", "example.com") is True


def test_subdomain_match():
    assert should_bypass_proxies("http://api.example.com", "example.com") is True


def test_leading_dot_matches_subdomain():
    assert should_bypass_proxies("http://api.example.com", ".example.com") is True


def test_leading_dot_matches_bare_domain():
    assert should_bypass_proxies("http://example.com", ".example.com") is True


def test_partial_domain_does_not_match():
    assert should_bypass_proxies("http://notexample.com", "example.com") is False


def test_comma_separated_list_with_spaces_and_empty_items():
    no_proxy = " other.org, , example.com "
    assert should_bypass_proxies("http://example.com", no_proxy) is True


def test_matching_port():
    assert should_bypass_proxies("http://example.com:8080", "example.com:8080") is True


def test_subdomain_with_matching_port():
    url = "http://api.example.com:8080"
    assert should_bypass_proxies(url, "example.com:8080") is True


def test_different_port_does_not_match():
    url = "http://example.com:9090"
    assert should_bypass_proxies(url, "example.com:8080") is False


def test_host_without_port_matches_any_port():
    assert should_bypass_proxies("http://example.com:9090", "example.com") is True


def test_credentials_are_not_part_of_hostname():
    url = "http://user:password@example.com/path"
    assert should_bypass_proxies(url, "example.com") is True


def test_exact_ipv4_match():
    assert should_bypass_proxies("http://192.168.1.5", "192.168.1.5") is True


def test_ipv4_inside_cidr():
    assert should_bypass_proxies("http://192.168.1.5:80", "192.168.1.0/24") is True


def test_ipv4_outside_cidr():
    assert should_bypass_proxies("http://192.168.2.5", "192.168.1.0/24") is False


def test_invalid_cidr_does_not_match():
    assert should_bypass_proxies("http://192.168.1.5", "192.168.1.0/99") is False


def test_lowercase_environment_variable_is_used(monkeypatch):
    monkeypatch.setenv("no_proxy", "example.com")
    assert should_bypass_proxies("http://example.com", None) is True


def test_uppercase_environment_variable_is_used(monkeypatch):
    monkeypatch.setenv("NO_PROXY", "example.com")
    assert should_bypass_proxies("http://example.com", None) is True


def test_lowercase_environment_variable_has_priority(monkeypatch):
    monkeypatch.setenv("NO_PROXY", "example.com")
    monkeypatch.setenv("no_proxy", "other.org")
    assert should_bypass_proxies("http://example.com", None) is False


def test_argument_overrides_environment(monkeypatch):
    monkeypatch.setenv("no_proxy", "example.com")
    assert should_bypass_proxies("http://example.com", "other.org") is False


def test_environment_is_restored_after_call(monkeypatch):
    monkeypatch.setenv("no_proxy", "original.org")
    should_bypass_proxies("http://example.com", "other.org")
    assert os.environ["no_proxy"] == "original.org"


def test_system_proxy_bypass_returns_true(monkeypatch):
    monkeypatch.setattr("requests.utils.proxy_bypass", lambda host: True)
    assert should_bypass_proxies("http://example.com", None) is True


@pytest.mark.parametrize("error", [TypeError, socket.gaierror])
def test_system_lookup_errors_return_false(monkeypatch, error):
    def fail(host):
        raise error("lookup failed")

    monkeypatch.setattr("requests.utils.proxy_bypass", fail)
    assert should_bypass_proxies("http://example.com", None) is False


def test_non_numeric_port_raises_value_error():
    with pytest.raises(ValueError):
        should_bypass_proxies("http://example.com:abc", "other.org")


def test_malformed_ipv6_url_raises_value_error():
    with pytest.raises(ValueError):
        should_bypass_proxies("http://[::1", None)


def test_integer_url_raises_error():
    with pytest.raises((AttributeError, TypeError)):
        should_bypass_proxies(123, None)


def test_integer_no_proxy_raises_error():
    with pytest.raises((AttributeError, TypeError)):
        should_bypass_proxies("http://example.com", 123)
