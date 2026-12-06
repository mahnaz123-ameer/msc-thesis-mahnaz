import gc
import pytest
from pydantic._internal._model_construction import (
    build_lenient_weakvaluedict,
    unpack_lenient_weakvaluedict,
)


class WeakTarget:
    pass


def test_build_lenient_weakvaluedict_none_and_empty():
    assert build_lenient_weakvaluedict(None) is None
    assert build_lenient_weakvaluedict({}) == {}


def test_build_lenient_weakvaluedict_mixed_values():
    obj = WeakTarget()
    d = {"obj": obj, "num": 42, "text": "hello"}
    built = build_lenient_weakvaluedict(d)
    assert built is not None
    assert built["num"] == 42
    assert built["text"] == "hello"
    unpacked = unpack_lenient_weakvaluedict(built)
    assert unpacked == {"obj": obj, "num": 42, "text": "hello"}


def test_build_lenient_weakvaluedict_drops_collected_object():
    obj = WeakTarget()
    built = build_lenient_weakvaluedict({"obj": obj, "keep": 1})
    del obj
    gc.collect()
    unpacked = unpack_lenient_weakvaluedict(built)
    assert unpacked == {"keep": 1}
