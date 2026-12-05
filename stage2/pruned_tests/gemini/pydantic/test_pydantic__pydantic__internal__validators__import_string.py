import json
import pytest
from pydantic._internal._validators import import_string
from pydantic_core import PydanticCustomError


def test_import_string_valid_path():
    assert import_string("json.loads") is json.loads
    assert import_string("json:dumps") is json.dumps


def test_import_string_non_string_passthrough():
    obj = object()
    assert import_string(obj) is obj
    assert import_string(123) == 123


def test_import_string_invalid_path():
    with pytest.raises(PydanticCustomError):
        import_string("nonexistent_pkg_xyz.nonexistent_attr")
