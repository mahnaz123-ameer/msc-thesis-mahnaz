import warnings
import pytest
from pydantic._internal._core_metadata import update_core_metadata
from pydantic.json_schema import PydanticJsonSchemaWarning


def test_update_core_metadata_functions_and_updates():
    meta = {}
    fn1 = lambda s, h: s
    fn2 = lambda s, h: s
    update_core_metadata(
        meta,
        pydantic_js_functions=[fn1],
        pydantic_js_annotation_functions=[fn2],
        pydantic_js_updates={"title": "A"},
    )
    update_core_metadata(
        meta,
        pydantic_js_updates={"description": "B"},
    )
    assert meta["pydantic_js_functions"] == [fn1]
    assert meta["pydantic_js_annotation_functions"] == [fn2]
    assert meta["pydantic_js_updates"] == {"title": "A", "description": "B"}


def test_update_core_metadata_extra_dict_and_callable():
    meta = {}
    update_core_metadata(meta, pydantic_js_extra={"a": 1})
    update_core_metadata(meta, pydantic_js_extra={"b": 2})
    assert meta["pydantic_js_extra"] == {"a": 1, "b": 2}

    with pytest.warns(PydanticJsonSchemaWarning):
        update_core_metadata(meta, pydantic_js_extra=lambda s: None)
    assert meta["pydantic_js_extra"] == {"a": 1, "b": 2}

    meta2 = {}
    cb = lambda s: None
    update_core_metadata(meta2, pydantic_js_extra=cb)
    update_core_metadata(meta2, pydantic_js_extra={"c": 3})
    assert meta2["pydantic_js_extra"] == {"c": 3}
