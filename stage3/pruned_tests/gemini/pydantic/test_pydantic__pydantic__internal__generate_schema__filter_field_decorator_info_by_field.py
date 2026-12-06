from types import SimpleNamespace
import pytest
from pydantic._internal._generate_schema import filter_field_decorator_info_by_field


def _make_dec(fields):
    return SimpleNamespace(info=SimpleNamespace(fields=fields))


def test_filter_field_decorator_info_by_field_matches():
    d1 = _make_dec(("a", "b"))
    d2 = _make_dec(("b", "c"))
    d3 = _make_dec(("*",))
    res = filter_field_decorator_info_by_field([d1, d2, d3], "a")
    assert res == [d1, d3]


def test_filter_field_decorator_info_by_field_none_match():
    d1 = _make_dec(("x",))
    assert filter_field_decorator_info_by_field([d1], "y") == []
    assert filter_field_decorator_info_by_field([], "y") == []
