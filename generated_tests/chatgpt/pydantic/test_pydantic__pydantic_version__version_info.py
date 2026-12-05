from pydantic.version import version_info
import pytest


def test_version_info_01_baseline_example():
    result = version_info()
    assert type(result).__name__ == 'str'
