from pydantic.networks import import_email_validator
import pytest
import pydantic.networks as networks


def test_import_succeeds_with_supported_version(monkeypatch):
    monkeypatch.setattr(networks, "version", lambda name: "2.0.0")
    assert import_email_validator() is None


def test_supported_patch_version(monkeypatch):
    monkeypatch.setattr(networks, "version", lambda name: "2.1.5")
    assert import_email_validator() is None


def test_supported_later_minor_version(monkeypatch):
    monkeypatch.setattr(networks, "version", lambda name: "2.99.0")
    assert import_email_validator() is None


def test_rejects_version_one(monkeypatch):
    monkeypatch.setattr(networks, "version", lambda name: "1.9.9")
    with pytest.raises(ImportError): import_email_validator()


def test_rejects_version_three(monkeypatch):
    monkeypatch.setattr(networks, "version", lambda name: "3.0.0")
    with pytest.raises(ImportError): import_email_validator()


def test_rejects_version_zero(monkeypatch):
    monkeypatch.setattr(networks, "version", lambda name: "0.9")
    with pytest.raises(ImportError): import_email_validator()


def test_rejects_empty_version(monkeypatch):
    monkeypatch.setattr(networks, "version", lambda name: "")
    with pytest.raises(ImportError): import_email_validator()


def test_checks_expected_distribution_name(monkeypatch):
    seen=[]
    monkeypatch.setattr(networks, "version", lambda name: seen.append(name) or "2.0")
    assert import_email_validator() is None
    assert seen == ["email-validator"]


def test_rejects_unparseable_major_version(monkeypatch):
    monkeypatch.setattr(networks, "version", lambda name: "x.0")
    with pytest.raises(ImportError): import_email_validator()


def test_supported_version_still_returns_none(monkeypatch):
    monkeypatch.setattr(networks, "version", lambda name: "2.7")
    assert import_email_validator() is None
