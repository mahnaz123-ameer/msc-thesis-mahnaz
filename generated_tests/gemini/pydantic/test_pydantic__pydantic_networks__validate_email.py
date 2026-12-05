from types import SimpleNamespace
import pytest
import pydantic.networks as networks_mod
from pydantic.networks import validate_email
from pydantic_core import PydanticCustomError


class FakeEmailNotValidError(ValueError):
    pass


def _install_fake_email_validator(monkeypatch):
    def fake_validate(email, check_deliverability=False):
        if "@" not in email:
            raise FakeEmailNotValidError("Missing @")
        local, domain = email.split("@", 1)
        return SimpleNamespace(normalized=f"{local}@{domain.lower()}", local_part=local)

    fake_mod = SimpleNamespace(
        validate_email=fake_validate,
        EmailNotValidError=FakeEmailNotValidError,
    )
    monkeypatch.setattr(networks_mod, "email_validator", fake_mod)


def test_validate_email_plain_and_pretty(monkeypatch):
    _install_fake_email_validator(monkeypatch)
    assert validate_email("alice@EXAMPLE.COM") == ("alice", "alice@example.com")
    assert validate_email("John Doe <john@EXAMPLE.COM>") == ("John Doe", "john@example.com")


def test_validate_email_too_long_and_crlf(monkeypatch):
    _install_fake_email_validator(monkeypatch)
    long_email = "a" * 2050 + "@example.com"
    with pytest.raises(PydanticCustomError):
        validate_email(long_email)
    with pytest.raises(PydanticCustomError):
        validate_email("a\r@example.com")
    with pytest.raises(PydanticCustomError):
        validate_email("a\n@example.com")


def test_validate_email_invalid_syntax(monkeypatch):
    _install_fake_email_validator(monkeypatch)
    with pytest.raises(PydanticCustomError):
        validate_email("not-an-email")
