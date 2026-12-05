import pytest
from fastapi.utils import get_path_param_names


def test_get_path_param_names_single() -> None:
    path = "/users/{user_id}"
    result = get_path_param_names(path)
    assert result == {"user_id"}


def test_get_path_param_names_multiple() -> None:
    path = "/users/{user_id}/items/{item_id}"
    result = get_path_param_names(path)
    assert result == {"user_id", "item_id"}


def test_get_path_param_names_none() -> None:
    path = "/users/profile/settings"
    result = get_path_param_names(path)
    assert result == set()


def test_get_path_param_names_duplicates() -> None:
    path = "/orgs/{org_id}/users/{org_id}/items/{item_id}"
    result = get_path_param_names(path)
    assert result == {"org_id", "item_id"}


def test_get_path_param_names_empty_braces() -> None:
    path = "/path/with/{}/empty"
    result = get_path_param_names(path)
    assert result == {""}


def test_get_path_param_names_nested_or_malformed() -> None:
    # re.findall("{(.*?)}", path) performs non-greedy matching per pair of braces
    path = "/path/{outer{inner}}"
    result = get_path_param_names(path)
    # The regex matches from the first '{' to the first '}', i.e., "{outer{inner}" -> "outer{inner"
    assert result == {"outer{inner"}


def test_get_path_param_names_adjacent() -> None:
    path = "/{param1}{param2}"
    result = get_path_param_names(path)
    assert result == {"param1", "param2"}
