from collections import defaultdict
from typing import Any, Callable
import pytest

from fastapi.encoders import generate_encoders_by_class_tuples


def test_generate_encoders_single_mapping():
    def dummy_encoder(v: Any) -> Any:
        return str(v)

    type_map = {int: dummy_encoder}
    result = generate_encoders_by_class_tuples(type_map)

    assert result == {dummy_encoder: (int,)}


def test_generate_encoders_multiple_types_same_encoder():
    def dummy_encoder(v: Any) -> Any:
        return str(v)

    type_map = {
        int: dummy_encoder,
        float: dummy_encoder,
    }
    result = generate_encoders_by_class_tuples(type_map)

    # Order of iteration matches insertion order in Python 3.7+
    assert result == {dummy_encoder: (int, float)}


def test_generate_encoders_multiple_different_encoders():
    def encoder_one(v: Any) -> Any:
        return 1

    def encoder_two(v: Any) -> Any:
        return 2

    type_map = {
        int: encoder_one,
        str: encoder_two,
        float: encoder_one,
    }
    result = generate_encoders_by_class_tuples(type_map)

    assert result == {
        encoder_one: (int, float),
        encoder_two: (str,),
    }


def test_generate_encoders_empty_dict():
    type_map: dict[Any, Callable[[Any], Any]] = {}
    result = generate_encoders_by_class_tuples(type_map)

    assert result == {}
    assert isinstance(result, dict)
