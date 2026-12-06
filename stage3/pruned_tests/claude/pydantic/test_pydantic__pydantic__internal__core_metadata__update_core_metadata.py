import warnings

import pytest

from pydantic._internal._core_metadata import update_core_metadata


def f1(schema, handler):
    return handler(schema)


def f2(schema, handler):
    return handler(schema)


def extra_callable(schema):
    schema["x"] = 1


def other_callable(schema):
    schema["y"] = 2


def test_no_kwargs_leaves_metadata_unchanged():
    md = {}
    assert update_core_metadata(md) is None
    assert md == {}


def test_js_functions_added():
    md = {}
    update_core_metadata(md, pydantic_js_functions=[f1])
    assert md == {"pydantic_js_functions": [f1]}


def test_js_functions_extended():
    md = {"pydantic_js_functions": [f1]}
    update_core_metadata(md, pydantic_js_functions=[f2])
    assert md["pydantic_js_functions"] == [f1, f2]


def test_empty_js_functions_ignored():
    md = {}
    update_core_metadata(md, pydantic_js_functions=[])
    assert md == {}


def test_js_annotation_functions():
    md = {}
    update_core_metadata(md, pydantic_js_annotation_functions=[f1])
    update_core_metadata(md, pydantic_js_annotation_functions=[f2])
    assert md["pydantic_js_annotation_functions"] == [f1, f2]


def test_js_updates_set():
    md = {}
    update_core_metadata(md, pydantic_js_updates={"title": "T"})
    assert md["pydantic_js_updates"] == {"title": "T"}


def test_js_updates_merged():
    md = {"pydantic_js_updates": {"title": "A", "description": "d"}}
    update_core_metadata(md, pydantic_js_updates={"title": "B", "examples": [1]})
    assert md["pydantic_js_updates"] == {"title": "B", "description": "d", "examples": [1]}


def test_js_updates_merge_does_not_mutate_input():
    existing = {"a": 1}
    new = {"b": 2}
    md = {"pydantic_js_updates": existing}
    update_core_metadata(md, pydantic_js_updates=new)
    assert existing == {"a": 1}
    assert new == {"b": 2}


def test_empty_js_updates_ignored():
    md = {}
    update_core_metadata(md, pydantic_js_updates={})
    assert "pydantic_js_updates" not in md


def test_js_extra_dict_set():
    md = {}
    update_core_metadata(md, pydantic_js_extra={"k": "v"})
    assert md["pydantic_js_extra"] == {"k": "v"}


def test_js_extra_dict_merged():
    md = {"pydantic_js_extra": {"a": 1, "b": 1}}
    update_core_metadata(md, pydantic_js_extra={"b": 2, "c": 3})
    assert md["pydantic_js_extra"] == {"a": 1, "b": 2, "c": 3}


def test_js_extra_callable_set_when_none():
    md = {}
    update_core_metadata(md, pydantic_js_extra=extra_callable)
    assert md["pydantic_js_extra"] is extra_callable


def test_js_extra_empty_dict_still_set():
    md = {}
    update_core_metadata(md, pydantic_js_extra={})
    assert md["pydantic_js_extra"] == {}


def test_js_extra_dict_then_callable_warns_and_keeps_dict():
    from pydantic.json_schema import PydanticJsonSchemaWarning

    md = {"pydantic_js_extra": {"a": 1}}
    with pytest.warns(PydanticJsonSchemaWarning):
        update_core_metadata(md, pydantic_js_extra=extra_callable)
    assert md["pydantic_js_extra"] == {"a": 1}


def test_js_extra_callable_replaced_by_callable():
    md = {"pydantic_js_extra": extra_callable}
    update_core_metadata(md, pydantic_js_extra=other_callable)
    assert md["pydantic_js_extra"] is other_callable


def test_js_extra_callable_replaced_by_dict():
    md = {"pydantic_js_extra": extra_callable}
    update_core_metadata(md, pydantic_js_extra={"z": 0})
    assert md["pydantic_js_extra"] == {"z": 0}


def test_js_extra_none_no_change():
    md = {"pydantic_js_extra": {"a": 1}}
    update_core_metadata(md, pydantic_js_extra=None)
    assert md == {"pydantic_js_extra": {"a": 1}}


def test_multiple_kwargs_at_once():
    md = {"other": 1}
    update_core_metadata(
        md,
        pydantic_js_functions=[f1],
        pydantic_js_annotation_functions=[f2],
        pydantic_js_updates={"title": "x"},
        pydantic_js_extra={"e": 1},
    )
    assert md == {
        "other": 1,
        "pydantic_js_functions": [f1],
        "pydantic_js_annotation_functions": [f2],
        "pydantic_js_updates": {"title": "x"},
        "pydantic_js_extra": {"e": 1},
    }


def test_no_warning_for_dict_merge():
    md = {"pydantic_js_extra": {"a": 1}}
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        update_core_metadata(md, pydantic_js_extra={"b": 2})


def test_kwargs_are_keyword_only():
    with pytest.raises(TypeError):
        update_core_metadata({}, [f1])


def test_metadata_must_be_positional():
    with pytest.raises(TypeError):
        update_core_metadata(core_metadata={})


def test_non_dict_metadata_raises():
    with pytest.raises(AttributeError):
        update_core_metadata(None, pydantic_js_functions=[f1])
