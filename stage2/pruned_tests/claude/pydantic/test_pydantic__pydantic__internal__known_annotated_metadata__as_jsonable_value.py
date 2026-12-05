import datetime
import uuid
from decimal import Decimal

import pytest

from pydantic._internal._known_annotated_metadata import as_jsonable_value


@pytest.mark.parametrize("value", [1, "text", 1.5, b"bytes", True, False, None, 0, ""])
def test_primitive_values_returned_unchanged(value):
    assert as_jsonable_value(value) is value


def test_list_is_converted():
    assert as_jsonable_value([1, 2, 3]) == [1, 2, 3]


def test_tuple_becomes_list():
    assert as_jsonable_value((1, 2)) == [1, 2]


def test_dict_is_converted():
    assert as_jsonable_value({"a": 1}) == {"a": 1}


def test_date_becomes_iso_string():
    assert as_jsonable_value(datetime.date(2020, 1, 2)) == "2020-01-02"


def test_decimal_becomes_string():
    assert as_jsonable_value(Decimal("1.5")) == "1.5"


def test_uuid_becomes_string():
    value = uuid.UUID("12345678-1234-5678-1234-567812345678")
    assert as_jsonable_value(value) == "12345678-1234-5678-1234-567812345678"


def test_set_becomes_list():
    result = as_jsonable_value({1})
    assert result == [1]


def test_int_subclass_is_serialized():
    class MyInt(int):
        pass

    result = as_jsonable_value(MyInt(5))
    assert result == 5


def test_empty_list():
    assert as_jsonable_value([]) == []


def test_unserializable_object_raises():
    class Unknown:
        pass

    with pytest.raises(Exception):
        as_jsonable_value(Unknown())
