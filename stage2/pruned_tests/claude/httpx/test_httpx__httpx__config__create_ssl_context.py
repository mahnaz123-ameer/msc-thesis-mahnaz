import ssl
import warnings

import pytest

from httpx._config import create_ssl_context


def test_default_returns_ssl_context(monkeypatch):
    monkeypatch.delenv("SSL_CERT_FILE", raising=False)
    monkeypatch.delenv("SSL_CERT_DIR", raising=False)
    ctx = create_ssl_context()
    assert isinstance(ctx, ssl.SSLContext)


def test_default_verifies_certificates(monkeypatch):
    monkeypatch.delenv("SSL_CERT_FILE", raising=False)
    monkeypatch.delenv("SSL_CERT_DIR", raising=False)
    ctx = create_ssl_context(verify=True)
    assert ctx.verify_mode == ssl.CERT_REQUIRED
    assert ctx.check_hostname is True


def test_default_loads_ca_certs(monkeypatch):
    monkeypatch.delenv("SSL_CERT_FILE", raising=False)
    monkeypatch.delenv("SSL_CERT_DIR", raising=False)
    ctx = create_ssl_context()
    assert ctx.cert_store_stats()["x509_ca"] > 0


def test_trust_env_false_ignores_env(monkeypatch):
    monkeypatch.setenv("SSL_CERT_FILE", "/nonexistent/path/to/cert.pem")
    ctx = create_ssl_context(trust_env=False)
    assert isinstance(ctx, ssl.SSLContext)
    assert ctx.verify_mode == ssl.CERT_REQUIRED


def test_verify_false_disables_verification():
    ctx = create_ssl_context(verify=False)
    assert isinstance(ctx, ssl.SSLContext)
    assert ctx.check_hostname is False
    assert ctx.verify_mode == ssl.CERT_NONE


def test_verify_false_is_client_protocol():
    ctx = create_ssl_context(verify=False)
    assert ctx.protocol == ssl.PROTOCOL_TLS_CLIENT


def test_passing_ssl_context_returns_same_object():
    custom = ssl.create_default_context()
    assert create_ssl_context(verify=custom) is custom


def test_each_call_returns_new_context():
    a = create_ssl_context(verify=False)
    b = create_ssl_context(verify=False)
    assert a is not b


def test_verify_str_deprecated_and_invalid_path_raises(tmp_path):
    missing = str(tmp_path / "missing.pem")
    with pytest.warns(DeprecationWarning):
        with pytest.raises((FileNotFoundError, OSError, ssl.SSLError)):
            create_ssl_context(verify=missing)


def test_verify_str_directory_capath(tmp_path):
    with pytest.warns(DeprecationWarning):
        ctx = create_ssl_context(verify=str(tmp_path))
    assert isinstance(ctx, ssl.SSLContext)


def test_cert_deprecated_and_missing_file_raises(tmp_path):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        with pytest.raises((FileNotFoundError, OSError, ssl.SSLError)):
            create_ssl_context(cert=str(tmp_path / "nope.pem"))


def test_cert_emits_deprecation_warning(tmp_path):
    with pytest.warns(DeprecationWarning):
        with pytest.raises((FileNotFoundError, OSError, ssl.SSLError)):
            create_ssl_context(verify=False, cert=(str(tmp_path / "c.pem"), str(tmp_path / "k.pem")))


def test_empty_cert_ignored():
    ctx = create_ssl_context(verify=False, cert="")
    assert ctx.verify_mode == ssl.CERT_NONE


def test_invalid_verify_type_returned_as_is():
    sentinel = object()
    assert create_ssl_context(verify=sentinel) is sentinel
