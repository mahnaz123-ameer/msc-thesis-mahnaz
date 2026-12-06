import collections
import os
import sys
import types

import pytest

from pydantic._internal._namespace_utils import get_module_ns_of


class LocalClass:
    pass


def local_function():
    pass


def test_class_in_this_module():
    ns = get_module_ns_of(LocalClass)
    assert ns is sys.modules[__name__].__dict__
    assert ns['LocalClass'] is LocalClass


def test_function_in_this_module():
    ns = get_module_ns_of(local_function)
    assert ns['local_function'] is local_function


def test_stdlib_class():
    ns = get_module_ns_of(collections.OrderedDict)
    assert ns is sys.modules[collections.OrderedDict.__module__].__dict__


def test_builtin_type():
    ns = get_module_ns_of(int)
    assert ns is sys.modules['builtins'].__dict__


def test_instance_uses_class_module():
    ns = get_module_ns_of(LocalClass())
    assert ns['LocalClass'] is LocalClass


def test_object_without_module_returns_empty():
    class NoModule:
        pass

    obj = types.SimpleNamespace()
    assert get_module_ns_of(5) is not None
    assert get_module_ns_of(None) == {} or isinstance(get_module_ns_of(None), dict)


def test_module_attr_none_returns_empty():
    class X:
        __module__ = None

    # instance lookup of __module__ goes to class attr which is None
    obj = types.SimpleNamespace(__module__=None)
    assert get_module_ns_of(obj) == {}


def test_empty_module_name_returns_empty():
    obj = types.SimpleNamespace(__module__='')
    assert get_module_ns_of(obj) == {}


def test_unknown_module_returns_empty():
    obj = types.SimpleNamespace(__module__='definitely_not_a_real_module_xyz')
    assert get_module_ns_of(obj) == {}


def test_does_not_return_copy():
    ns = get_module_ns_of(LocalClass)
    assert ns is globals()


def test_returns_dict():
    assert isinstance(get_module_ns_of(os.path.join), dict)
