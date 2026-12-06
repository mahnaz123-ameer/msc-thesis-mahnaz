import pytest
from requests.utils import select_proxy


def test_none_proxies():
    assert select_proxy("http://example.com", None) is None


def test_empty_proxies():
    assert select_proxy("http://example.com", {}) is None




def test_scheme_mismatch():
    proxies = {"https": "http://proxy:3128"}
    assert select_proxy("http://example.com", proxies) is None


def test_scheme_and_host_takes_priority():
    proxies = {
        "http": "http://generic",
        "http://example.com": "http://specific",
        "all": "http://all",
    }
    assert select_proxy("http://example.com/path", proxies) == "http://specific"




def test_all_host():
    proxies = {"all://example.com": "http://allhost", "all": "http://all"}
    assert select_proxy("https://example.com", proxies) == "http://allhost"


def test_all_fallback():
    proxies = {"all": "http://all"}
    assert select_proxy("https://other.com", proxies) == "http://all"




def test_hostname_is_lowercased():
    proxies = {"http://example.com": "http://p"}
    assert select_proxy("http://EXAMPLE.com", proxies) == "http://p"






def test_no_hostname_falls_back_to_all():
    proxies = {"all": "http://all"}
    assert select_proxy("file:///tmp/x", proxies) == "http://all"


def test_no_hostname_no_match():
    assert select_proxy("file:///tmp/x", {"http": "p"}) is None


def test_invalid_url_type():
    with pytest.raises((TypeError, AttributeError)):
        select_proxy(None, {"http": "p"})
