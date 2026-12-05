from requests.utils import select_proxy


def test_select_proxy_precedence():
    proxies = {
        "http://example.com": "http://specific:8080",
        "http": "http://scheme:8080",
        "all://example.com": "http://allhost:8080",
        "all": "http://all:8080",
    }
    assert select_proxy("http://example.com/path", proxies) == "http://specific:8080"
    assert select_proxy("http://other.com/path", proxies) == "http://scheme:8080"
    assert select_proxy("https://example.com/path", proxies) == "http://allhost:8080"
    assert select_proxy("https://other.com/path", proxies) == "http://all:8080"


def test_select_proxy_no_hostname():
    proxies = {"ftp": "http://ftp-proxy:8080", "all": "http://all:8080"}
    assert select_proxy("ftp:///path", proxies) == "http://ftp-proxy:8080"
    assert select_proxy("gopher:///path", proxies) == "http://all:8080"


def test_select_proxy_none_or_empty():
    assert select_proxy("http://example.com", None) is None
    assert select_proxy("http://example.com", {}) is None
