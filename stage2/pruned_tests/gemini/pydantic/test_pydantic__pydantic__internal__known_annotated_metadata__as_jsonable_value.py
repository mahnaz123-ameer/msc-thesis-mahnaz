from datetime import datetime, date
from decimal import Decimal
from enum import Enum
import pytest

from pydantic._internal._known_annotated_metadata import as_jsonable_value


def test_normal_jsonable_primitives():
    """Test that basic primitive types are returned as-is."""
    assert as_jsonable_value(123) == 123
    assert as_jsonable_value("hello") == "hello"
    assert as_jsonable_value(3.14) == 3.14
    assert as_jsonable_value(b"bytes") == b"bytes"
    assert as_jsonable_value(True) is True
    assert as_jsonable_value(False) is False
    assert as_jsonable_value(None) is None


def test_complex_types_handled_by_to_jsonable_python():
    """Test that types not in the primitive whitelist are passed to to_jsonable_python."""
    dt = datetime(2023, 1, 1, 12, 0, 0)
    assert as_jsonable_value(dt) == "2023-01-01T12:00:00"

    d = date(2023, 1, 1)
    assert as_jsonable_value(d) == "2023-01-01"

    dec = Decimal("10.5")
    assert as_jsonable_value(dec) == "10.5" or as_jsonable_value(dec) == 10.5


def test_enum_handling():
    """Test handling of Enums via to_jsonable_python."""
    class Color(Enum):
        RED = "red"
        BLUE = "blue"

    assert as_jsonable_value(Color.RED) == "red"


def test_collections_handling():
    """Test handling of collections like lists, dicts, and sets."""
    assert as_jsonable_value([1, 2, 3]) == [1, 2, 3]
    assert as_jsonable_value({"a": 1}) == {"a": 1}
    # Sets are typically converted to lists or similar by to_jsonable_python
    assert sorted(as_jsonable_value({1, 2})) == [1, 2]


def test_edge_cases_subclasses():
    """Test subclasses of primitive types (e.g., bool is a subclass of int in Python)."""
    # bool is explicitly in the allowed tuple, but what about a custom int subclass?
    class CustomInt(int):
        pass

    val = CustomInt(42)
    # CustomInt is not strictly `int` according to `type(v) not in (...)` check,
    # so it should fall back to to_jsonable_python.
    assert as_jsonable_value(val) == 42


def test_invalid_or_unsupported_types():
    """Test objects that cannot be easily serialized raise appropriate errors."""
    class UnsupportedObject:
        pass

    obj = UnsupportedObject()
    with pytest.raises(TypeError):
        as_jsonable_value(obj)
