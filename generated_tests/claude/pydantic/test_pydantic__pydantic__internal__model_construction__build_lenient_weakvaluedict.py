import gc
import weakref

import pytest

from pydantic._internal._model_construction import build_lenient_weakvaluedict


class Obj:
    pass


def test_none_returns_none():
    assert build_lenient_weakvaluedict(None) is None


def test_empty_dict_returns_empty_dict():
    assert build_lenient_weakvaluedict({}) == {}


def test_non_weakrefable_values_kept_as_is():
    d = {'a': 1, 'b': 'x', 'c': (1, 2), 'd': None}
    result = build_lenient_weakvaluedict(d)
    assert result == d


def test_weakrefable_value_becomes_weakref():
    o = Obj()
    result = build_lenient_weakvaluedict({'o': o})
    proxy = result['o']
    assert isinstance(proxy, weakref.ref)
    assert proxy() is o


def test_class_values_become_weakrefs():
    class Local:
        pass

    result = build_lenient_weakvaluedict({'cls': Local})
    assert isinstance(result['cls'], weakref.ref)
    assert result['cls']() is Local


def test_weakref_dies_after_object_deleted():
    o = Obj()
    result = build_lenient_weakvaluedict({'o': o})
    del o
    gc.collect()
    assert result['o']() is None


def test_returns_new_dict_not_mutating_input():
    o = Obj()
    d = {'o': o, 'n': 5}
    result = build_lenient_weakvaluedict(d)
    assert result is not d
    assert d['o'] is o
    assert d['n'] == 5


def test_mixed_values():
    o = Obj()
    result = build_lenient_weakvaluedict({'o': o, 'i': 3})
    assert result['i'] == 3
    assert result['o']() is o


def test_keys_preserved_in_order():
    d = {'z': 1, 'a': Obj(), 'm': 'x'}
    assert list(build_lenient_weakvaluedict(d).keys()) == ['z', 'a', 'm']


def test_list_and_dict_values_not_weakrefable():
    lst = [1]
    dct = {'k': 1}
    result = build_lenient_weakvaluedict({'l': lst, 'd': dct})
    assert result['l'] is lst
    assert result['d'] is dct


def test_function_values_become_weakrefs():
    def f():
        pass

    result = build_lenient_weakvaluedict({'f': f})
    assert result['f']() is f


def test_invalid_input_raises():
    with pytest.raises(AttributeError):
        build_lenient_weakvaluedict([('a', 1)])
