from unittest.mock import patch
import pytest

from requests.utils import should_bypass_proxies


def test_should_bypass_proxies_hostname_match_and_suffix():
    with patch("requests.utils.proxy_bypass", return_value=False):
        assert should_bypass_proxies("http://example.com/path", "example.com") is True
        assert should_bypass_proxies("http://api.example.com/path", ".example.com") is True
        assert should_bypass_proxies("http://other.org/path", "example.com") is False


def test_should_bypass_proxies_hostname_with_port():
    with patch("requests.utils.proxy_bypass", return_value=False):
        assert should_bypass_proxies("http://localhost:8080/api", "localhost:8080") is True
        assert should_bypass_proxies("http://localhost:9000/api", "localhost:8080") is False


def test_should_bypass_proxies_ipv4_exact_and_cidr():
    with patch("requests.utils.proxy_bypass", return_value=False):
        assert should_bypass_proxies("http://127.0.0.1:5000", "127.0.0.1") is True
        assert should_bypass_proxies("http://10.0.0.5/test", "10.0.0.0/8") is True
        assert should_bypass_proxies("http://192.168.1.10/test", "10.0.0.0/8") is False


def test_should_bypass_proxies_reads_env_when_no_proxy_is_none():
    with (
        patch.dict("os.environ", {"no_proxy": "internal.local"}, clear=False),
        patch("requests.utils.proxy_bypass", return_value=False),
    ):
        assert should_bypass_proxies("http://internal.local/status", None) is True


def test_should_bypass_proxies_url_without_hostname_and_proxy_bypass_fallback():
    with patch("requests.utils.proxy_bypass", return_value=False):
        assert should_bypass_proxies("file:///etc/hosts", None) is True

    with patch("requests.utils.proxy_bypass", return_value=True):
        assert should_bypass_proxies("http://bypassed.example", "") is True

    with patch("requests.utils.proxy_bypass", side_effect=TypeError("bad host")):
        assert should_bypass_proxies("http://example.com", "") is False


def test_should_bypass_proxies_invalid_inputs_raise_expected_exceptions():
    with pytest.raises(AttributeError):
        should_bypass_proxies("http://example.com", 12345)  # type: ignore[arg-type]

    with pytest.raises(AttributeError):
        should_bypass_proxies(None, "example.com")  # type: ignore[arg-type]
