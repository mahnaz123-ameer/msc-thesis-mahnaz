import builtins
import types
import pytest
import pydantic.networks as networks_mod
from pydantic.networks import import_email_validator


def test_import_email_validator_success(monkeypatch):
    fake_mod = types.ModuleType("email_validator")
    monkeypatch.setitem(__import__("sys").modules, "email_validator", fake_mod)
    monkeypatch.setattr(networks_mod, "version", lambda pkg: "2.1.0")
    import_email_validator()
    assert networks_mod.email_validator is fake_mod


def test_import_email_validator_missing_package(monkeypatch):
    real_import = builtins.__import__

    def fake_import(name, *args, **kwargs):
        if name == "email_validator":
            raise ImportError("No module named email_validator")
        return real_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", fake_import)
    with pytest.raises(ImportError, match="email-validator is not installed"):
        import_email_validator()


def test_import_email_validator_old_version(monkeypatch):
    fake_mod = types.ModuleType("email_validator")
    monkeypatch.setitem(__import__("sys").modules, "email_validator", fake_mod)
    monkeypatch.setattr(networks_mod, "version", lambda pkg: "1.3.0")
    with pytest.raises(ImportError, match="version >= 2.0 required"):
        import_email_validator()
