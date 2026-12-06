from collections import OrderedDict
import pytest

from requests.sessions import merge_setting


def test_merge_setting_merges_two_mappings_with_request_override():
    session_cfg = {"a": "1", "b": "2"}
    request_cfg = {"b": "20", "c": "3"}

    merged = merge_setting(request_cfg, session_cfg)

    assert isinstance(merged, OrderedDict)
    assert dict(merged) == {"a": "1", "b": "20", "c": "3"}


def test_merge_setting_none_settings_fallbacks():
    assert merge_setting({"timeout": 5}, None) == {"timeout": 5}
    assert merge_setting(None, {"timeout": 10}) == {"timeout": 10}
    assert merge_setting(None, None) is None


def test_merge_setting_non_mapping_returns_request_setting():
    assert merge_setting(False, True) is False
    assert merge_setting("new.pem", {"ca": "old.pem"}) == "new.pem"
    assert merge_setting({"ca": "new.pem"}, False) == {"ca": "new.pem"}


def test_merge_setting_removes_keys_set_to_none_in_request():
    session_cfg = {"keep": "yes", "drop": "no"}
    request_cfg = {"drop": None, "add": "ok"}

    merged = merge_setting(request_cfg, session_cfg, dict_class=dict)

    assert merged == {"keep": "yes", "add": "ok"}
    assert "drop" not in merged


def test_merge_setting_empty_mappings_and_custom_dict_class():
    merged = merge_setting({}, {"x": 1}, dict_class=dict)
    assert type(merged) is dict
    assert merged == {"x": 1}

    assert dict(merge_setting({}, {})) == {}


def test_merge_setting_invalid_inputs_raise_expected_exceptions():
    with pytest.raises(TypeError):
        merge_setting({"a": 1}, {"b": 2}, dict_class="not-a-callable")  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        merge_setting({"a": 1}, {"b": 2}, dict_class=int)
