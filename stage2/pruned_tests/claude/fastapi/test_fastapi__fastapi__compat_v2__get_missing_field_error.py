import pytest

from fastapi._compat.v2 import get_missing_field_error


def test_returns_dict():
    assert isinstance(get_missing_field_error(("body", "name")), dict)


def test_type_is_missing():
    assert get_missing_field_error(("body", "name"))["type"] == "missing"


def test_message_is_field_required():
    assert get_missing_field_error(("query", "q"))["msg"] == "Field required"


def test_loc_is_preserved():
    assert get_missing_field_error(("body", "item", "name"))["loc"] == ("body", "item", "name")


def test_integer_loc_items():
    assert get_missing_field_error(("body", "items", 0))["loc"] == ("body", "items", 0)


def test_single_element_loc():
    assert get_missing_field_error(("header",))["loc"] == ("header",)


def test_empty_loc():
    error = get_missing_field_error(())
    assert error["loc"] == ()
    assert error["type"] == "missing"


def test_input_is_none():
    assert get_missing_field_error(("body", "x"))["input"] is None


def test_no_url_included():
    assert "url" not in get_missing_field_error(("body", "x"))


def test_expected_keys():
    error = get_missing_field_error(("path", "item_id"))
    assert {"type", "loc", "msg", "input"} <= set(error)


def test_each_call_returns_new_dict():
    a = get_missing_field_error(("body", "x"))
    b = get_missing_field_error(("body", "x"))
    assert a == b
    assert a is not b


def test_missing_argument_raises():
    with pytest.raises(TypeError):
        get_missing_field_error()


def test_invalid_loc_item_type_raises():
    with pytest.raises((TypeError, ValueError)):
        get_missing_field_error(("body", object()))
