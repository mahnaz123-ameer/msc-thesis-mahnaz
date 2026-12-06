import pytest

from pydantic._internal._utils import update_not_none


def test_adds_non_none_values():
    m = {}
    update_not_none(m, a=1, b='x')
    assert m == {'a': 1, 'b': 'x'}


def test_skips_none_values():
    m = {}
    update_not_none(m, a=None, b=2)
    assert m == {'b': 2}


def test_returns_none():
    assert update_not_none({}, a=1) is None


def test_no_updates():
    m = {'x': 1}
    update_not_none(m)
    assert m == {'x': 1}


def test_overwrites_existing_key():
    m = {'a': 1}
    update_not_none(m, a=5)
    assert m == {'a': 5}


def test_none_does_not_remove_existing_key():
    m = {'a': 1}
    update_not_none(m, a=None)
    assert m == {'a': 1}


def test_falsy_values_kept():
    m = {}
    update_not_none(m, a=0, b='', c=False, d=[], e={})
    assert m == {'a': 0, 'b': '', 'c': False, 'd': [], 'e': {}}


def test_all_none():
    m = {'k': 'v'}
    update_not_none(m, a=None, b=None)
    assert m == {'k': 'v'}


def test_mutates_in_place():
    m = {}
    same = m
    update_not_none(m, z=3)
    assert same is m and same == {'z': 3}


def test_dict_unpacking():
    m = {}
    update_not_none(m, **{'a': 1, 'b': None})
    assert m == {'a': 1}


def test_invalid_mapping_raises():
    with pytest.raises(AttributeError):
        update_not_none([], a=1)


def test_positional_kwargs_not_allowed():
    with pytest.raises(TypeError):
        update_not_none({}, {'a': 1})
