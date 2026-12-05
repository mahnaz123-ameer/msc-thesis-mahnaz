import re

import pytest

import pydantic.version as version_module
from pydantic.version import version_short


def test_returns_string():
    assert isinstance(version_short(), str)


def test_matches_major_minor_pattern():
    assert re.fullmatch(r"\d+\.\d+", version_short())


def test_is_prefix_of_full_version():
    assert version_module.VERSION.startswith(version_short())


def test_three_part_version(monkeypatch):
    monkeypatch.setattr(version_module, "VERSION", "2.1.1")
    assert version_short() == "2.1"


def test_prerelease_version(monkeypatch):
    monkeypatch.setattr(version_module, "VERSION", "2.10.0b1")
    assert version_short() == "2.10"


def test_two_part_version_unchanged(monkeypatch):
    monkeypatch.setattr(version_module, "VERSION", "3.0")
    assert version_short() == "3.0"


def test_single_part_version(monkeypatch):
    monkeypatch.setattr(version_module, "VERSION", "3")
    assert version_short() == "3"


def test_empty_version(monkeypatch):
    monkeypatch.setattr(version_module, "VERSION", "")
    assert version_short() == ""


def test_arguments_raise_type_error():
    with pytest.raises(TypeError):
        version_short("2.1.1")
