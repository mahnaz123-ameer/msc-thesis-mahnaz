import dataclasses
import datetime
import decimal
import enum
import uuid
from collections import deque
from pathlib import PurePosixPath
from typing import Optional

import pytest
from pydantic import BaseModel, Field

from fastapi.encoders import jsonable_encoder


class Color(enum.Enum):
    RED = "red"
    ONE = 1


class Item(BaseModel):
    name: str
    price: float = 1.0
    note: Optional[str] = None


class Aliased(BaseModel):
    item_name: str = Field(alias="itemName")


@dataclasses.dataclass
class Point:
    x: int
    y: int


@pytest.mark.parametrize("value", ["s", 1, 1.5, None, True])
def test_primitives_passthrough(value):
    assert jsonable_encoder(value) == value


def test_enum_value():
    assert jsonable_encoder(Color.RED) == "red"
    assert jsonable_encoder(Color.ONE) == 1


def test_pure_path():
    assert jsonable_encoder(PurePosixPath("/a/b")) == "/a/b"


def test_datetime_and_date():
    dt = datetime.datetime(2020, 1, 2, 3, 4, 5)
    assert jsonable_encoder(dt) == "2020-01-02T03:04:05"
    assert jsonable_encoder(datetime.date(2021, 5, 6)) == "2021-05-06"


def test_uuid():
    u = uuid.UUID("12345678-1234-5678-1234-567812345678")
    assert jsonable_encoder(u) == "12345678-1234-5678-1234-567812345678"


def test_decimal():
    assert jsonable_encoder(decimal.Decimal("1")) == 1
    assert jsonable_encoder(decimal.Decimal("1.5")) == 1.5


def test_bytes():
    assert jsonable_encoder(b"abc") == "abc"


def test_sequences_become_lists():
    assert jsonable_encoder((1, 2)) == [1, 2]
    assert jsonable_encoder(deque([1, 2])) == [1, 2]
    assert sorted(jsonable_encoder({3, 1})) == [1, 3]
    assert sorted(jsonable_encoder(frozenset({"a"}))) == ["a"]
    assert jsonable_encoder(x for x in range(3)) == [0, 1, 2]


def test_nested_dict():
    data = {"a": [1, {"b": Color.RED}], "c": None}
    assert jsonable_encoder(data) == {"a": [1, {"b": "red"}], "c": None}


def test_dict_exclude_none():
    assert jsonable_encoder({"a": 1, "b": None}, exclude_none=True) == {"a": 1}


def test_dict_include_exclude():
    data = {"a": 1, "b": 2, "c": 3}
    assert jsonable_encoder(data, include={"a", "b"}) == {"a": 1, "b": 2}
    assert jsonable_encoder(data, exclude={"a"}) == {"b": 2, "c": 3}


def test_include_as_list_converted_to_set():
    assert jsonable_encoder({"a": 1, "b": 2}, include=["a"]) == {"a": 1}


def test_sqlalchemy_safe_drops_sa_keys():
    data = {"_sa_instance_state": "x", "a": 1}
    assert jsonable_encoder(data) == {"a": 1}
    assert jsonable_encoder(data, sqlalchemy_safe=False) == data


def test_pydantic_model():
    assert jsonable_encoder(Item(name="x")) == {"name": "x", "price": 1.0, "note": None}


def test_pydantic_model_exclude_options():
    item = Item(name="x")
    assert jsonable_encoder(item, exclude_unset=True) == {"name": "x"}
    assert jsonable_encoder(item, exclude_none=True) == {"name": "x", "price": 1.0}
    assert jsonable_encoder(Item(name="x", price=1.0), exclude_defaults=True) == {"name": "x"}
    assert jsonable_encoder(item, include={"name"}) == {"name": "x"}
    assert jsonable_encoder(item, exclude={"price", "note"}) == {"name": "x"}


def test_pydantic_by_alias():
    m = Aliased(itemName="foo")
    assert jsonable_encoder(m) == {"itemName": "foo"}
    assert jsonable_encoder(m, by_alias=False) == {"item_name": "foo"}


def test_dataclass():
    assert jsonable_encoder(Point(1, 2)) == {"x": 1, "y": 2}


def test_custom_encoder_exact_type():
    result = jsonable_encoder(Point(1, 2), custom_encoder={Point: lambda p: f"{p.x},{p.y}"})
    assert result == "1,2"


def test_custom_encoder_subclass():
    class Base:
        pass

    class Child(Base):
        pass

    assert jsonable_encoder(Child(), custom_encoder={Base: lambda o: "base"}) == "base"


def test_custom_encoder_nested_in_dict():
    out = jsonable_encoder({"when": datetime.date(2020, 1, 1)}, custom_encoder={datetime.date: lambda d: d.year})
    assert out == {"when": 2020}


def test_object_with_vars():
    class Obj:
        def __init__(self):
            self.a = 1
            self.b = "x"

    assert jsonable_encoder(Obj()) == {"a": 1, "b": "x"}


def test_object_convertible_to_dict():
    pairs = [("k", "v")]

    class Pairs:
        def __iter__(self):
            return iter(pairs)

    assert jsonable_encoder(Pairs()) == {"k": "v"}


def test_unencodable_raises_value_error():
    with pytest.raises(ValueError):
        jsonable_encoder(object())


def test_non_string_dict_keys_encoded():
    assert jsonable_encoder({Color.RED: 1}) == {"red": 1}


def test_empty_containers():
    assert jsonable_encoder({}) == {}
    assert jsonable_encoder([]) == []
