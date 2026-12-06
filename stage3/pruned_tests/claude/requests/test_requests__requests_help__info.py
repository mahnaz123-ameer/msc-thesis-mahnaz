import json
import platform

import pytest
import requests
from requests.help import info


def test_returns_dict():
    assert isinstance(info(), dict)


def test_has_expected_top_level_keys():
    expected = {
        "platform",
        "implementation",
        "system_ssl",
        "using_pyopenssl",
        "using_charset_normalizer",
        "pyOpenSSL",
        "urllib3",
        "chardet",
        "charset_normalizer",
        "cryptography",
        "idna",
        "requests",
    }
    assert set(info().keys()) == expected


def test_requests_version_matches():
    assert info()["requests"]["version"] == requests.__version__


def test_platform_info_matches_platform_module():
    result = info()["platform"]
    assert result["system"] == platform.system()
    assert result["release"] == platform.release()


def test_platform_oserror_gives_unknown(monkeypatch):
    def boom():
        raise OSError("fail")

    monkeypatch.setattr(platform, "system", boom)
    result = info()["platform"]
    assert result == {"system": "Unknown", "release": "Unknown"}


def test_implementation_has_name_and_version():
    impl = info()["implementation"]
    assert "name" in impl
    assert "version" in impl
    assert impl["name"] == platform.python_implementation()


def test_urllib3_version():
    import urllib3

    assert info()["urllib3"]["version"] == urllib3.__version__


def test_booleans():
    result = info()
    assert isinstance(result["using_pyopenssl"], bool)
    assert isinstance(result["using_charset_normalizer"], bool)


def test_system_ssl_is_hex_string():
    version = info()["system_ssl"]["version"]
    assert isinstance(version, str)
    if version:
        int(version, 16)


def test_pyopenssl_info_structure():
    py = info()["pyOpenSSL"]
    assert "version" in py
    assert "openssl_version" in py


def test_chardet_and_charset_normalizer_structure():
    result = info()
    assert "version" in result["chardet"]
    assert "version" in result["charset_normalizer"]


def test_json_serializable():
    json.dumps(info())


def test_takes_no_arguments():
    with pytest.raises(TypeError):
        info(1)


def test_repeated_calls_equal():
    assert info() == info()
