import pytest
from fastapi.utils import deep_dict_update


def test_deep_dict_update_merges_nested_dicts_and_lists():
    main_dict = {"a": {"x": 1, "y": 2}, "items": [1, 2], "keep": True}
    update_dict = {"a": {"y": 20, "z": 30}, "items": [3], "new": "ok"}
    deep_dict_update(main_dict, update_dict)
    assert main_dict == {
        "a": {"x": 1, "y": 20, "z": 30},
        "items": [1, 2, 3],
        "keep": True,
        "new": "ok",
    }


def test_deep_dict_update_overwrites_mismatched_types():
    main_dict = {"a": {"x": 1}, "b": [1, 2]}
    deep_dict_update(main_dict, {"a": "str", "b": 99})
    assert main_dict == {"a": "str", "b": 99}


def test_deep_dict_update_empty_update():
    main_dict = {"a": 1}
    deep_dict_update(main_dict, {})
    assert main_dict == {"a": 1}


def test_deep_dict_update_invalid_input():
    with pytest.raises(AttributeError):
        deep_dict_update({}, None)  # type: ignore[arg-type]
