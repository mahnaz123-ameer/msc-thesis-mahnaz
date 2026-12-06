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




def test_method_lowercased():
    assert _call(name="f", path="/a", method="POST").endswith("_post")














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
