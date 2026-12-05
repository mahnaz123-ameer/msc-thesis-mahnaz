from requests.help import info
import json
import pytest


def test_info_01_normal_example():
    result = info()
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"platform": {"system": "Darwin", "release": "24.6.0"}, "implementation": {"name": "CPython", "version": "3.14.2"}, "system_ssl": {"version": "30000120"}, "using_pyopenssl": false, "using_charset_normalizer": true, "pyOpenSSL": {"version": null, "openssl_version": ""}, "urllib3": {"version": "2.8.0"}, "chardet": {"version": null}, "charset_normalizer": {"version": "3.5.2"}, "cryptography": {"version": ""}, "idna": {"version": "3.20"}, "requests": {"version": "2.34.2"}}'
