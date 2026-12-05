import sys
import pytest
from pydantic._internal._namespace_utils import get_module_ns_of


class LocalClass:
    pass


def test_get_module_ns_of_current_module():
    ns = get_module_ns_of(LocalClass)
    assert ns is sys.modules[__name__].__dict__
    assert "LocalClass" in ns


def test_get_module_ns_of_missing_module():
    class FakeObj:
        __module__ = "nonexistent_module_12345"

    assert get_module_ns_of(FakeObj) == {}


def test_get_module_ns_of_no_module_attr():
    assert get_module_ns_of(object()) == {}
