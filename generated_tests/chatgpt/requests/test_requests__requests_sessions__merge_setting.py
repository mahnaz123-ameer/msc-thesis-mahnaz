from collections import OrderedDict, UserDict

import pytest

from requests.sessions import merge_setting


def test_returns_request_setting_when_session_setting_is_none():
    request_setting = {"a": 1}
    assert merge_setting(request_setting, None) is request_setting


def test_returns_session_setting_when_request_setting_is_none():
    session_setting = {"a": 1}
    assert merge_setting(None, session_setting) is session_setting


def test_returns_none_when_both_settings_are_none():
    assert merge_setting(None, None) is None


def test_merges_two_dictionaries():
    result = merge_setting(
        {"request": "value"},
        {"session": "value"},
    )

    assert result == OrderedDict([
        ("session", "value"),
        ("request", "value"),
    ])


def test_request_setting_overrides_session_setting():
    result = merge_setting(
        {"timeout": 10},
        {"timeout": 5},
    )

    assert result == {"timeout": 10}


def test_preserves_session_keys_not_overridden_by_request():
    result = merge_setting(
        {"b": 2},
        {"a": 1, "b": 1, "c": 3},
    )

    assert result == {"a": 1, "b": 2, "c": 3}


def test_merges_empty_request_dictionary():
    result = merge_setting({}, {"a": 1})

    assert result == {"a": 1}


def test_merges_empty_session_dictionary():
    result = merge_setting({"a": 1}, {})

    assert result == {"a": 1}


def test_merges_two_empty_dictionaries():
    result = merge_setting({}, {})

    assert result == {}


def test_removes_keys_with_none_values_from_request_setting():
    result = merge_setting(
        {"a": None},
        {"a": 1, "b": 2},
    )

    assert result == {"b": 2}


def test_removes_keys_with_none_values_from_session_setting():
    result = merge_setting(
        {},
        {"a": None, "b": 2},
    )

    assert result == {"b": 2}


def test_removes_none_values_from_both_settings():
    result = merge_setting(
        {"a": None, "c": 3},
        {"a": 1, "b": None, "d": 4},
    )

    assert result == {"c": 3, "d": 4}


def test_none_request_value_removes_existing_session_key():
    result = merge_setting(
        {"timeout": None},
        {"timeout": 30},
    )

    assert "timeout" not in result


def test_none_request_value_does_not_remove_unrelated_session_keys():
    result = merge_setting(
        {"a": None},
        {"a": 1, "b": 2},
    )

    assert result == {"b": 2}


def test_preserves_false_values():
    result = merge_setting(
        {"verify": False},
        {"verify": True, "stream": False},
    )

    assert result == {"verify": False, "stream": False}


def test_preserves_zero_values():
    result = merge_setting(
        {"timeout": 0},
        {"timeout": 10, "retries": 0},
    )

    assert result == {"timeout": 0, "retries": 0}


def test_preserves_empty_string_values():
    result = merge_setting(
        {"value": ""},
        {"value": "default", "other": ""},
    )

    assert result == {"value": "", "other": ""}


def test_returns_request_setting_when_settings_are_not_both_mappings():
    request_setting = "request"
    session_setting = {"a": 1}

    assert merge_setting(request_setting, session_setting) is request_setting


def test_returns_request_setting_when_session_setting_is_not_mapping():
    request_setting = {"a": 1}
    session_setting = "session"

    assert merge_setting(request_setting, session_setting) is request_setting


def test_returns_request_setting_when_both_settings_are_non_mappings():
    request_setting = "request"
    session_setting = "session"

    assert merge_setting(request_setting, session_setting) is request_setting


def test_returns_request_setting_when_request_setting_is_list():
    request_setting = [1, 2, 3]
    session_setting = {"a": 1}

    assert merge_setting(request_setting, session_setting) is request_setting


def test_returns_request_setting_when_session_setting_is_list():
    request_setting = {"a": 1}
    session_setting = [1, 2, 3]

    assert merge_setting(request_setting, session_setting) is request_setting


def test_supports_user_dict_mappings():
    request_setting = UserDict({"b": 2})
    session_setting = UserDict({"a": 1})

    result = merge_setting(request_setting, session_setting)

    assert result == {"a": 1, "b": 2}


def test_supports_ordered_dict_inputs():
    request_setting = OrderedDict([("b", 2)])
    session_setting = OrderedDict([("a", 1)])

    result = merge_setting(request_setting, session_setting)

    assert isinstance(result, OrderedDict)
    assert list(result.items()) == [("a", 1), ("b", 2)]


def test_uses_custom_dict_class():
    result = merge_setting(
        {"b": 2},
        {"a": 1},
        dict_class=dict,
    )

    assert type(result) is dict
    assert result == {"a": 1, "b": 2}


def test_uses_custom_ordered_dict_class():
    result = merge_setting(
        {"b": 2},
        {"a": 1},
        dict_class=OrderedDict,
    )

    assert isinstance(result, OrderedDict)
    assert list(result.keys()) == ["a", "b"]


def test_custom_dict_class_receives_merged_settings():
    class TrackingDict(dict):
        initialized_with = None

        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            type(self).initialized_with = dict(self)

    result = merge_setting(
        {"b": 2},
        {"a": 1},
        dict_class=TrackingDict,
    )

    assert isinstance(result, TrackingDict)
    assert result == {"a": 1, "b": 2}
    assert TrackingDict.initialized_with == {"a": 1}


def test_preserves_insertion_order():
    result = merge_setting(
        {"second": 2, "third": 3},
        {"first": 1, "second": 1},
    )

    assert list(result.keys()) == ["first", "second", "third"]


def test_does_not_modify_original_request_dictionary():
    request_setting = {"b": 2, "c": None}
    original = request_setting.copy()

    merge_setting(request_setting, {"a": 1})

    assert request_setting == original


def test_does_not_modify_original_session_dictionary():
    session_setting = {"a": 1, "b": 2}
    original = session_setting.copy()

    merge_setting({"b": 3}, session_setting)

    assert session_setting == original


def test_does_not_modify_original_dictionaries_when_removing_none_values():
    request_setting = {"a": None}
    session_setting = {"a": 1, "b": None, "c": 3}

    merge_setting(request_setting, session_setting)

    assert request_setting == {"a": None}
    assert session_setting == {"a": 1, "b": None, "c": 3}


def test_handles_integer_keys():
    result = merge_setting(
        {2: "request"},
        {1: "session", 2: "old"},
    )

    assert result == {1: "session", 2: "request"}


def test_handles_none_as_a_dictionary_value():
    result = merge_setting(
        {"a": None, "b": "value"},
        {"a": "old", "c": "other"},
    )

    assert result == {"b": "value", "c": "other"}


def test_handles_mapping_with_none_key():
    result = merge_setting(
        {None: "request"},
        {"a": 1},
    )

    assert result == {"a": 1, None: "request"}


def test_returns_request_setting_for_non_mapping_request_and_none_session():
    request_setting = object()

    assert merge_setting(request_setting, None) is request_setting


def test_returns_session_setting_for_none_request_and_non_mapping_session():
    session_setting = object()

    assert merge_setting(None, session_setting) is session_setting


def test_raises_type_error_when_custom_dict_class_is_invalid():
    with pytest.raises(TypeError):
        merge_setting({"a": 1}, {"b": 2}, dict_class=None)


def test_raises_type_error_when_custom_dict_class_cannot_be_instantiated():
    class InvalidDict:
        def __init__(self, required_argument):
            pass

    with pytest.raises(TypeError):
        merge_setting({"a": 1}, {"b": 2}, dict_class=InvalidDict)
