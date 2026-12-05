import ssl
import pytest
from httpx._config import create_ssl_context


def test_create_ssl_context_verify_true(monkeypatch):
    monkeypatch.delenv("SSL_CERT_FILE", raising=False)
    monkeypatch.delenv("SSL_CERT_DIR", raising=False)
    ctx = create_ssl_context(verify=True)
    assert isinstance(ctx, ssl.SSLContext)
    assert ctx.verify_mode == ssl.CERT_REQUIRED


def test_create_ssl_context_verify_false():
    ctx = create_ssl_context(verify=False)
    assert isinstance(ctx, ssl.SSLContext)
    assert ctx.check_hostname is False
    assert ctx.verify_mode == ssl.CERT_NONE


def test_create_ssl_context_existing_context():
    custom = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    assert create_ssl_context(verify=custom) is custom


def test_create_ssl_context_verify_dir_warns(tmp_path):
    with pytest.warns(DeprecationWarning):
        ctx = create_ssl_context(verify=str(tmp_path))
    assert isinstance(ctx, ssl.SSLContext)
