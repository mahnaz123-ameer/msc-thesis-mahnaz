import gc
import pytest
from pydantic._internal._model_construction import (
    build_lenient_weakvaluedict,
    unpack_lenient_weakvaluedict,
)


class WeakTarget:
    pass


def test_unpack_lenient_weakvaluedict_none_and_empty():
    assert unpack_lenient_weakvaluedict(None) is None
    assert unpack_lenient_weakvaluedict({}) == {}


def test_unpack_lenient_weakvaluedict_plain_values():
    assert unpack_lenient_weakvaluedict({"a": 1, "b": "x"}) == {"a": 1, "b": "x"}


def test_unpack_lenient_weakvaluedict_weakref_lifecycle():
    obj = WeakTarget()
    packed = build_lenient_weakvaluedict({"obj": obj, "const": 99})
    assert unpack_lenient_weakvaluedict(packed) == {"obj": obj, "const": 99}
    del obj
    gc.collect()
    assert unpack_lenient_weakvaluedict(packed) == {"const": 99}
