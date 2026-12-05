import pytest

from fastapi.utils import get_path_param_names


def test_single_param():
    assert get_path_param_names("/items/{item_id}") == {"item_id"}


def test_multiple_params():
    assert get_path_param_names("/users/{user_id}/items/{item_id}") == {"user_id", "item_id"}


def test_no_params():
    assert get_path_param_names("/items/") == set()


def test_empty_path():
    assert get_path_param_names("") == set()


def test_duplicate_params_deduplicated():
    assert get_path_param_names("/{id}/{id}") == {"id"}


def test_path_converter_kept_in_name():
    assert get_path_param_names("/files/{file_path:path}") == {"file_path:path"}


def test_empty_braces():
    assert get_path_param_names("/items/{}") == {""}


def test_adjacent_params():
    assert get_path_param_names("/{a}{b}") == {"a", "b"}


def test_param_inside_segment():
    assert get_path_param_names("/report-{year}.csv") == {"year"}


def test_unclosed_brace_ignored():
    assert get_path_param_names("/items/{item_id") == set()


def test_closing_brace_only():
    assert get_path_param_names("/items/item_id}") == set()


def test_non_greedy_matching():
    assert get_path_param_names("{a}/static/{b}") == {"a", "b"}


def test_returns_set():
    assert isinstance(get_path_param_names("/{x}"), set)


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        get_path_param_names(None)


def test_bytes_raises_type_error():
    with pytest.raises(TypeError):
        get_path_param_names(b"/{x}")
