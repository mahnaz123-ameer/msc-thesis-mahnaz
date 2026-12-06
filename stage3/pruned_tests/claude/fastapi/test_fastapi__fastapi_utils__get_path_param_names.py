import pytest

from fastapi.utils import get_path_param_names


def test_single_param():
    assert get_path_param_names("/items/{item_id}") == {"item_id"}


def test_multiple_params():
    assert get_path_param_names("/users/{user_id}/items/{item_id}") == {"user_id", "item_id"}


def test_no_params():
    assert get_path_param_names("/items/") == set()




















def test_returns_set():
    assert isinstance(get_path_param_names("/{x}"), set)


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        get_path_param_names(None)


def test_bytes_raises_type_error():
    with pytest.raises(TypeError):
        get_path_param_names(b"/{x}")
