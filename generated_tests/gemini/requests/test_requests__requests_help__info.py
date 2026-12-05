from unittest.mock import patch
from requests.help import info


def test_info_structure_and_keys():
    data = info()
    expected_keys = {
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
    assert expected_keys.issubset(data.keys())
    assert "system" in data["platform"]
    assert "release" in data["platform"]
    assert "version" in data["requests"]
    assert isinstance(data["using_pyopenssl"], bool)


def test_info_platform_oserror_fallback():
    with patch("platform.system", side_effect=OSError("unavailable")):
        data = info()
    assert data["platform"] == {"system": "Unknown", "release": "Unknown"}


def test_info_optional_dependencies_none():
    with (
        patch("requests.help.charset_normalizer", None),
        patch("requests.help.chardet", None),
        patch("requests.help.OpenSSL", None),
        patch("requests.help.pyopenssl", None),
    ):
        data = info()
    assert data["charset_normalizer"] == {"version": None}
    assert data["chardet"] == {"version": None}
    assert data["pyOpenSSL"] == {"version": None, "openssl_version": ""}
    assert data["using_pyopenssl"] is False
    assert data["using_charset_normalizer"] is True
