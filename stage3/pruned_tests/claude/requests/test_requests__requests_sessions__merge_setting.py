from collections import OrderedDict
from types import MappingProxyType

import pytest

from requests.sessions import merge_setting


def test_session_none_returns_request_setting():
    request = {"a": 1}
    assert merge_setting(request, None) is request


def test_request_none_returns_session_setting():
    session = {"a": 1}
    assert merge_setting(None, session) is session


def test_both_none_returns_none():
    assert merge_setting(None, None) is None


@pytest.mark.parametrize("request_value", [False, 0, "", {}.keys()])
def test_falsy_request_value_overrides_non_mapping_session(request_value):
    assert merge_setting(request_value, True) is request_value


def test_non_mapping_request_overrides_mapping_session():
    assert merge_setting("value", {"a": 1}) == "value"


def test_mapping_request_overrides_non_mapping_session():
    request = {"a": 1}
    assert merge_setting(request, "value") is request


def test_lists_are_not_merged():
    request = [1]
    assert merge_setting(request, [2]) is request


def test_dictionaries_are_merged():
    assert merge_setting({"b": 2}, {"a": 1}) == {"a": 1, "b": 2}


def test_request_value_takes_precedence():
    assert merge_setting({"a": 2}, {"a": 1}) == {"a": 2}


def test_default_result_is_ordered_dict_with_stable_order():
    result = merge_setting({"c": 3, "a": 10}, {"a": 1, "b": 2})
    assert isinstance(result, OrderedDict)
    assert list(result.items()) == [("a", 10), ("b", 2), ("c", 3)]


def test_custom_dict_class():
    result = merge_setting({"b": 2}, {"a": 1}, dict_class=dict)
    assert type(result) is dict
    assert result == {"a": 1, "b": 2}


def test_request_none_value_removes_session_key():
    assert merge_setting({"a": None}, {"a": 1, "b": 2}) == {"b": 2}


def test_session_none_value_is_removed():
    assert merge_setting({}, {"a": None, "b": 2}) == {"b": 2}


def test_request_can_replace_session_none_value():
    assert merge_setting({"a": 1}, {"a": None}) == {"a": 1}


def test_new_request_key_with_none_is_removed():
    assert merge_setting({"a": None}, {}) == {}


def test_falsy_values_are_kept():
    request = {"a": False, "b": 0, "c": ""}
    assert merge_setting(request, {}) == request


def test_empty_dictionaries_create_empty_result():
    assert merge_setting({}, {}) == {}


def test_nested_dictionaries_are_replaced_not_merged():
    result = merge_setting({"a": {"y": 2}}, {"a": {"x": 1}})
    assert result == {"a": {"y": 2}}


def test_non_dict_mappings_are_merged():
    request = MappingProxyType({"b": 2})
    session = MappingProxyType({"a": 1})
    assert merge_setting(request, session) == {"a": 1, "b": 2}


def test_inputs_are_not_mutated():
    request = {"a": None, "b": 2}
    session = {"a": 1}
    result = merge_setting(request, session)
    assert result is not request
    assert result is not session
    assert request == {"a": None, "b": 2}
    assert session == {"a": 1}


def test_invalid_dict_class_raises_type_error():
    with pytest.raises(TypeError):
        merge_setting({"a": 1}, {"b": 2}, dict_class=None)


def test_dict_class_without_update_raises_attribute_error():
    with pytest.raises(AttributeError):
        merge_setting({"a": 1}, {"b": 2}, dict_class=list)


def test_invalid_dict_class_is_unused_when_session_is_none():
    assert merge_setting("value", None, dict_class=None) == "value"


def test_missing_arguments_raise_type_error():
    with pytest.raises(TypeError):
        merge_setting()
