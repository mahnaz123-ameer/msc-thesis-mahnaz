import platform
import sys

import pytest

from pydantic.version import version_info
from pydantic.version import VERSION


def test_returns_string():
    assert isinstance(version_info(), str)


def test_contains_expected_keys():
    info = version_info()
    for key in (
        "pydantic version:",
        "pydantic-core version:",
        "pydantic-core build:",
        "python version:",
        "platform:",
        "related packages:",
        "commit:",
    ):
        assert key in info


def test_has_seven_lines():
    assert len(version_info().splitlines()) == 7


def test_pydantic_version_value():
    info = version_info()
    line = [l for l in info.splitlines() if "pydantic version:" in l][0]
    assert line.split("pydantic version:")[1].strip() == VERSION


def test_keys_right_aligned_to_30_chars():
    for line in version_info().splitlines():
        key_part = line.split(":", 1)[0] + ":"
        assert len(key_part) == 30
        assert line[30] == " "


def test_python_version_has_no_newlines():
    info = version_info()
    line = [l for l in info.splitlines() if "python version:" in l][0]
    assert sys.version.replace("\n", " ") in line


def test_platform_included():
    assert platform.platform() in version_info()


def test_pydantic_core_version_present():
    from pydantic_core import __version__ as core_version

    assert core_version in version_info()


def test_deterministic():
    assert version_info() == version_info()


def test_no_arguments_accepted():
    with pytest.raises(TypeError):
        version_info("extra")
