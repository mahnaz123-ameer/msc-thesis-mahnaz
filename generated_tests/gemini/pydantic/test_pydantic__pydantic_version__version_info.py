import pytest
from pydantic.version import version_info


def test_version_info_contains_expected_fields():
    info = version_info()
    assert isinstance(info, str)
    assert "pydantic version:" in info
    assert "pydantic-core version:" in info
    assert "python version:" in info
    assert "platform:" in info
