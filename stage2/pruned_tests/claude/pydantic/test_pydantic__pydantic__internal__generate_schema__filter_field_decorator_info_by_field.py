from types import SimpleNamespace

import pytest

from pydantic._internal._generate_schema import filter_field_decorator_info_by_field


def make_dec(*fields, name='v'):
    return SimpleNamespace(info=SimpleNamespace(fields=tuple(fields), check_fields=None), name=name)


def test_returns_matching_decorators():
    d1 = make_dec('a', name='d1')
    d2 = make_dec('b', name='d2')
    result = filter_field_decorator_info_by_field([d1, d2], 'a')
    assert result == [d1]


def test_star_matches_any_field():
    d = make_dec('*')
    assert filter_field_decorator_info_by_field([d], 'anything') == [d]


def test_multiple_fields_decorator():
    d = make_dec('a', 'b', 'c')
    assert filter_field_decorator_info_by_field([d], 'b') == [d]
    assert filter_field_decorator_info_by_field([d], 'z') == []


def test_no_matches_returns_empty_list():
    d = make_dec('a')
    assert filter_field_decorator_info_by_field([d], 'x') == []


def test_empty_input():
    assert filter_field_decorator_info_by_field([], 'a') == []


def test_preserves_order():
    d1 = make_dec('a', name='1')
    d2 = make_dec('*', name='2')
    d3 = make_dec('b', name='3')
    d4 = make_dec('a', 'b', name='4')
    result = filter_field_decorator_info_by_field([d1, d2, d3, d4], 'a')
    assert result == [d1, d2, d4]


def test_returns_list_type():
    result = filter_field_decorator_info_by_field(iter([make_dec('a')]), 'a')
    assert isinstance(result, list)
    assert len(result) == 1


def test_accepts_generator():
    decs = (make_dec('x') for _ in range(3))
    assert len(filter_field_decorator_info_by_field(decs, 'x')) == 3


def test_case_sensitive():
    assert filter_field_decorator_info_by_field([make_dec('Name')], 'name') == []


def test_empty_field_name():
    assert filter_field_decorator_info_by_field([make_dec('a')], '') == []


def test_decorator_with_no_fields():
    assert filter_field_decorator_info_by_field([make_dec()], 'a') == []


def test_non_iterable_raises():
    with pytest.raises(TypeError):
        filter_field_decorator_info_by_field(None, 'a')
