import pytest
from pydantic._internal._utils import all_identical


def test_all_identical_same_objects():
    a, b = object(), object()
    assert all_identical([a, b, a], [a, b, a]) is True
    assert all_identical([], []) is True


def test_all_identical_equal_but_different_objects():
    a, b = object(), object()
    assert all_identical([a, b, [a]], [a, b, [a]]) is False


def test_all_identical_different_lengths():
    a = object()
    assert all_identical([a], [a, a]) is False
    assert all_identical([a, a], [a]) is False


def test_all_identical_generators():
    objs = [object(), object()]
    assert all_identical((x for x in objs), (x for x in objs)) is True
