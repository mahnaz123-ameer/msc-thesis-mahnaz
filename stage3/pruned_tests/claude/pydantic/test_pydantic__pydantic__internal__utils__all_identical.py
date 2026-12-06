import pytest

from pydantic._internal._utils import all_identical


def test_same_objects():
    a, b = object(), object()
    assert all_identical([a, b, a], [a, b, a]) is True


def test_equal_but_not_identical():
    a, b = object(), object()
    assert all_identical([a, b, [a]], [a, b, [a]]) is False


def test_empty_iterables():
    assert all_identical([], []) is True


def test_different_lengths():
    a = object()
    assert all_identical([a], [a, a]) is False
    assert all_identical([a, a], [a]) is False


def test_one_empty():
    assert all_identical([], [object()]) is False
    assert all_identical([object()], []) is False


def test_different_order():
    a, b = object(), object()
    assert all_identical([a, b], [b, a]) is False


def test_same_list_object():
    lst = [object(), object()]
    assert all_identical(lst, lst) is True


def test_small_ints_identical():
    assert all_identical([1, 2, 3], (1, 2, 3)) is True


def test_none_values():
    assert all_identical([None, None], [None, None]) is True


def test_mixed_iterable_types():
    a = object()
    assert all_identical((a,), iter([a])) is True


def test_generators():
    a, b = object(), object()
    assert all_identical((x for x in [a, b]), (x for x in [a, b])) is True


def test_strings_iterate_chars():
    assert all_identical('abc', 'abc') is True


def test_dicts_compare_keys():
    k = object()
    assert all_identical({k: 1}, {k: 2}) is True


def test_non_iterable_raises():
    with pytest.raises(TypeError):
        all_identical(1, [1])
