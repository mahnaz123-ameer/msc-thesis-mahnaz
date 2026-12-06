import gc
import weakref

import pytest

from pydantic._internal._model_construction import unpack_lenient_weakvaluedict
from pydantic._internal._model_construction import build_lenient_weakvaluedict


class Obj:
    pass


def test_none_returns_none():
    assert unpack_lenient_weakvaluedict(None) is None


def test_empty_dict():
    assert unpack_lenient_weakvaluedict({}) == {}


def test_plain_values_pass_through():
    d = {'a': 1, 'b': 'two', 'c': None}
    assert unpack_lenient_weakvaluedict(d) == d


def test_returns_new_dict():
    d = {'a': 1}
    result = unpack_lenient_weakvaluedict(d)
    assert result is not d


def test_roundtrip_with_build():
    o = Obj()
    original = {'o': o, 'n': 42, 's': 'x'}
    packed = build_lenient_weakvaluedict(original)
    assert unpack_lenient_weakvaluedict(packed) == original
    assert unpack_lenient_weakvaluedict(packed)['o'] is o


def test_dead_weakref_is_dropped():
    o = Obj()
    packed = build_lenient_weakvaluedict({'o': o, 'n': 1})
    del o
    gc.collect()
    result = unpack_lenient_weakvaluedict(packed)
    assert 'o' not in result
    assert result == {'n': 1}


def test_standard_weakref_is_not_unpacked():
    o = Obj()
    r = weakref.ref(o)
    result = unpack_lenient_weakvaluedict({'r': r})
    assert result['r'] is r


def test_none_value_kept():
    assert unpack_lenient_weakvaluedict({'k': None}) == {'k': None}


def test_key_order_preserved():
    o = Obj()
    packed = build_lenient_weakvaluedict({'b': 1, 'a': o, 'c': 3})
    assert list(unpack_lenient_weakvaluedict(packed)) == ['b', 'a', 'c']


def test_invalid_input_raises():
    with pytest.raises(AttributeError):
        unpack_lenient_weakvaluedict([1, 2])
