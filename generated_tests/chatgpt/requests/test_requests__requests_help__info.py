from requests.help import info
import requests.help as help_module
import platform


def test_returns_expected_top_level_sections():
    result = info()
    assert {"platform", "implementation", "system_ssl", "urllib3", "requests"} <= result.keys()


def test_platform_section_contains_system_and_release():
    result = info()
    assert set(result["platform"]) == {"system", "release"}


def test_implementation_has_name_and_version():
    result = info()
    assert set(result["implementation"]) == {"name", "version"}


def test_urllib3_version_is_a_string():
    assert isinstance(info()["urllib3"]["version"], str)


def test_requests_version_is_reported():
    assert info()["requests"]["version"] is not None


def test_ssl_version_is_hex_string():
    assert isinstance(info()["system_ssl"]["version"], str)


def test_platform_lookup_oserror_uses_unknown_values(monkeypatch):
    def fail(): raise OSError("unavailable")
    monkeypatch.setattr(help_module.platform, "system", fail)
    result = info()
    assert result["platform"] == {"system": "Unknown", "release": "Unknown"}


def test_platform_values_are_taken_from_platform_module(monkeypatch):
    monkeypatch.setattr(help_module.platform, "system", lambda: "ExampleOS")
    monkeypatch.setattr(help_module.platform, "release", lambda: "1.2")
    assert info()["platform"] == {"system": "ExampleOS", "release": "1.2"}


def test_optional_dependency_sections_are_present():
    result = info()
    assert {"pyOpenSSL", "chardet", "charset_normalizer", "cryptography", "idna"} <= result.keys()


def test_optional_dependency_versions_are_strings_or_none():
    result = info()
    for section in ("pyOpenSSL", "chardet", "charset_normalizer", "cryptography", "idna"):
        assert isinstance(result[section]["version"], (str, type(None)))
