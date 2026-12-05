import pytest
from fastapi._compat.v2 import get_missing_field_error


def test_get_missing_field_error_with_string_loc():
    loc = ("username",)
    error = get_missing_field_error(loc)
    
    assert isinstance(error, dict)
    assert error["type"] == "missing"
    assert error["loc"] == loc
    assert error["msg"] == "Field required"
    assert error["input"] is None


def test_get_missing_field_error_with_mixed_loc():
    loc = ("users", 0, "email")
    error = get_missing_field_error(loc)
    
    assert isinstance(error, dict)
    assert error["type"] == "missing"
    assert error["loc"] == loc
    assert error["msg"] == "Field required"
    assert error["input"] is None


def test_get_missing_field_error_with_empty_loc():
    loc = ()
    error = get_missing_field_error(loc)
    
    assert isinstance(error, dict)
    assert error["type"] == "missing"
    assert error["loc"] == ()
    assert error["msg"] == "Field required"
    assert error["input"] is None


def test_get_missing_field_error_with_integer_loc():
    loc = (42,)
    error = get_missing_field_error(loc)
    
    assert isinstance(error, dict)
    assert error["type"] == "missing"
    assert error["loc"] == loc
    assert error["msg"] == "Field required"
    assert error["input"] is None
