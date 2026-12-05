from collections import deque
from dataclasses import dataclass
from enum import Enum
from pathlib import PurePath
import pytest
from fastapi.encoders import jsonable_encoder


class Color(Enum):
    RED = "red"


@dataclass
class Box:
    x: int
    y: str


def test_jsonable_encoder_primitives_and_containers():
    assert jsonable_encoder("abc") == "abc"
    assert jsonable_encoder(42) == 42
    assert jsonable_encoder(None) is None
    assert jsonable_encoder(deque([1, 2])) == [1, 2]
    assert jsonable_encoder((1, 2)) == [1, 2]


def test_jsonable_encoder_enum_path_dataclass():
    assert jsonable_encoder(Color.RED) == "red"
    assert jsonable_encoder(PurePath("a/b")) == "a/b"
    assert jsonable_encoder(Box(1, "hi")) == {"x": 1, "y": "hi"}


def test_jsonable_encoder_dict_include_exclude_none_and_sa():
    data = {"a": 1, "b": None, "_sa_instance_state": "internal", "c": 3}
    assert jsonable_encoder(data, exclude_none=True) == {"a": 1, "c": 3}
    assert jsonable_encoder(data, include={"a", "c"}) == {"a": 1, "c": 3}
    assert jsonable_encoder(data, exclude={"c"}, sqlalchemy_safe=False) == {
        "a": 1,
        "b": None,
        "_sa_instance_state": "internal",
    }


def test_jsonable_encoder_custom_encoder():
    class Custom:
        def __init__(self, v):
            self.v = v

    res = jsonable_encoder(Custom(5), custom_encoder={Custom: lambda o: f"custom:{o.v}"})
    assert res == "custom:5"
