import pytest

from fastapi.utils import deep_dict_update


def test_add_new_keys():
    main = {"a": 1}
    deep_dict_update(main, {"b": 2})
    assert main == {"a": 1, "b": 2}


def test_overwrite_scalar():
    main = {"a": 1}
    deep_dict_update(main, {"a": 2})
    assert main == {"a": 2}


def test_returns_none():
    assert deep_dict_update({}, {"a": 1}) is None


def test_nested_dict_merge():
    main = {"a": {"x": 1, "y": 2}}
    deep_dict_update(main, {"a": {"y": 3, "z": 4}})
    assert main == {"a": {"x": 1, "y": 3, "z": 4}}


def test_deeply_nested_merge():
    main = {"a": {"b": {"c": 1}}}
    deep_dict_update(main, {"a": {"b": {"d": 2}}})
    assert main == {"a": {"b": {"c": 1, "d": 2}}}


def test_nested_dict_mutated_in_place():
    inner = {"x": 1}
    main = {"a": inner}
    deep_dict_update(main, {"a": {"y": 2}})
    assert main["a"] is inner
    assert inner == {"x": 1, "y": 2}


def test_lists_concatenated():
    main = {"tags": ["a"]}
    deep_dict_update(main, {"tags": ["b", "c"]})
    assert main == {"tags": ["a", "b", "c"]}


def test_list_concat_creates_new_list():
    original = ["a"]
    main = {"tags": original}
    deep_dict_update(main, {"tags": ["b"]})
    assert original == ["a"]


def test_dict_replaced_by_non_dict():
    main = {"a": {"x": 1}}
    deep_dict_update(main, {"a": 5})
    assert main == {"a": 5}


def test_scalar_replaced_by_dict():
    main = {"a": 1}
    deep_dict_update(main, {"a": {"x": 1}})
    assert main == {"a": {"x": 1}}


def test_list_replaced_by_non_list():
    main = {"a": [1]}
    deep_dict_update(main, {"a": (2,)})
    assert main == {"a": (2,)}


def test_empty_update():
    main = {"a": 1}
    deep_dict_update(main, {})
    assert main == {"a": 1}


def test_empty_main():
    main = {}
    deep_dict_update(main, {"a": {"b": [1]}})
    assert main == {"a": {"b": [1]}}


def test_update_dict_not_modified():
    update = {"a": {"b": 1}}
    deep_dict_update({"a": {"c": 2}}, update)
    assert update == {"a": {"b": 1}}


def test_none_value_overwrites():
    main = {"a": {"x": 1}}
    deep_dict_update(main, {"a": None})
    assert main == {"a": None}


def test_openapi_like_merge():
    main = {"responses": {"200": {"description": "OK"}}}
    deep_dict_update(main, {"responses": {"200": {"content": {}}, "404": {"description": "NF"}}})
    assert main == {
        "responses": {
            "200": {"description": "OK", "content": {}},
            "404": {"description": "NF"},
        }
    }


def test_non_dict_update_raises():
    with pytest.raises(AttributeError):
        deep_dict_update({}, [("a", 1)])


def test_none_main_raises():
    with pytest.raises(TypeError):
        deep_dict_update(None, {"a": 1})
