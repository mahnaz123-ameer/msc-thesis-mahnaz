import sys
import types

import pytest

from pydantic.networks import import_email_validator
import pydantic.networks as networks


def test_missing_package_raises_import_error(monkeypatch):
    monkeypatch.setitem(sys.modules, 'email_validator', None)
    with pytest.raises(ImportError, match='email-validator is not installed'):
        import_email_validator()


def test_missing_package_message_has_install_hint(monkeypatch):
    monkeypatch.setitem(sys.modules, 'email_validator', None)
    with pytest.raises(ImportError) as exc_info:
        import_email_validator()
    assert "pip install 'pydantic[email]'" in str(exc_info.value)
    assert isinstance(exc_info.value.__cause__, ImportError)


def test_version_2_succeeds(monkeypatch):
    fake = types.ModuleType('email_validator')
    monkeypatch.setitem(sys.modules, 'email_validator', fake)
    monkeypatch.setattr(networks, 'version', lambda name: '2.1.0')
    assert import_email_validator() is None


def test_sets_global_module(monkeypatch):
    fake = types.ModuleType('email_validator')
    monkeypatch.setitem(sys.modules, 'email_validator', fake)
    monkeypatch.setattr(networks, 'version', lambda name: '2.0.0')
    monkeypatch.setattr(networks, 'email_validator', None, raising=False)
    import_email_validator()
    assert networks.email_validator is fake


def test_version_1_raises(monkeypatch):
    fake = types.ModuleType('email_validator')
    monkeypatch.setitem(sys.modules, 'email_validator', fake)
    monkeypatch.setattr(networks, 'version', lambda name: '1.3.1')
    with pytest.raises(ImportError, match='version >= 2.0 required'):
        import_email_validator()


def test_version_3_raises(monkeypatch):
    fake = types.ModuleType('email_validator')
    monkeypatch.setitem(sys.modules, 'email_validator', fake)
    monkeypatch.setattr(networks, 'version', lambda name: '3.0.0')
    with pytest.raises(ImportError):
        import_email_validator()


def test_version_called_with_distribution_name(monkeypatch):
    fake = types.ModuleType('email_validator')
    monkeypatch.setitem(sys.modules, 'email_validator', fake)
    calls = []

    def fake_version(name):
        calls.append(name)
        return '2.2.0'

    monkeypatch.setattr(networks, 'version', fake_version)
    import_email_validator()
    assert calls == ['email-validator']


def test_version_without_dot(monkeypatch):
    fake = types.ModuleType('email_validator')
    monkeypatch.setitem(sys.modules, 'email_validator', fake)
    monkeypatch.setattr(networks, 'version', lambda name: '2')
    assert import_email_validator() is None


def test_version_20_is_not_2(monkeypatch):
    fake = types.ModuleType('email_validator')
    monkeypatch.setitem(sys.modules, 'email_validator', fake)
    monkeypatch.setattr(networks, 'version', lambda name: '20.0')
    with pytest.raises(ImportError):
        import_email_validator()


def test_takes_no_arguments():
    with pytest.raises(TypeError):
        import_email_validator('x')
