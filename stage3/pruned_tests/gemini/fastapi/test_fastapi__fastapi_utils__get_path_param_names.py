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








