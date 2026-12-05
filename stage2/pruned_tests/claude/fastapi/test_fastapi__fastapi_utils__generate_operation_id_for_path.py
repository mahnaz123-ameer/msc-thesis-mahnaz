import warnings

import pytest

from fastapi.exceptions import FastAPIDeprecationWarning
from fastapi.utils import generate_operation_id_for_path


def _call(**kwargs):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return generate_operation_id_for_path(**kwargs)


def test_emits_deprecation_warning():
    with pytest.warns(FastAPIDeprecationWarning, match="deprecated"):
        generate_operation_id_for_path(name="read_items", path="/items/", method="GET")


def test_basic_operation_id():
    assert _call(name="read_items", path="/items/", method="GET") == "read_items_items__get"


def test_path_params_replaced():
    assert (
        _call(name="read_item", path="/items/{item_id}", method="GET")
        == "read_item_items__item_id__get"
    )


def test_method_lowercased():
    assert _call(name="f", path="/a", method="POST").endswith("_post")


def test_already_lowercase_method():
    assert _call(name="f", path="/a", method="delete") == "f_a_delete"


def test_non_word_chars_in_name_replaced():
    assert _call(name="my-func", path="/x", method="GET") == "my_func_x_get"


def test_dots_and_dashes_replaced():
    assert _call(name="n", path="/v1.0/some-thing", method="PUT") == "n_v1_0_some_thing_put"


def test_empty_name_and_path():
    assert _call(name="", path="", method="GET") == "_get"


def test_empty_method():
    assert _call(name="f", path="/", method="") == "f__"


def test_unicode_word_characters_kept():
    assert _call(name="café", path="/ñ", method="GET") == "café_ñ_get"


def test_returns_string():
    assert isinstance(_call(name="a", path="/b", method="GET"), str)


def test_arguments_are_keyword_only():
    with pytest.raises(TypeError):
        generate_operation_id_for_path("f", "/a", "GET")


def test_missing_argument_raises():
    with pytest.raises(TypeError):
        _call(name="f", path="/a")


def test_non_string_method_raises():
    with pytest.raises(AttributeError):
        _call(name="f", path="/a", method=None)
