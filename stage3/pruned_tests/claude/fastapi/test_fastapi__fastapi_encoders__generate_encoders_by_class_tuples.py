import datetime
from collections import defaultdict
from decimal import Decimal

import pytest

from fastapi.encoders import generate_encoders_by_class_tuples


def test_empty_map():
    result = generate_encoders_by_class_tuples({})
    assert dict(result) == {}


def test_single_entry():
    result = generate_encoders_by_class_tuples({int: str})
    assert dict(result) == {str: (int,)}


def test_distinct_encoders():
    result = generate_encoders_by_class_tuples({int: str, Decimal: float})
    assert dict(result) == {str: (int,), float: (Decimal,)}


def test_shared_encoder_groups_types():
    def iso(o):
        return o.isoformat()

    result = generate_encoders_by_class_tuples(
        {datetime.date: iso, datetime.datetime: iso, datetime.time: iso}
    )
    assert set(result.keys()) == {iso}
    assert result[iso] == (datetime.date, datetime.datetime, datetime.time)


def test_order_of_types_preserved():
    result = generate_encoders_by_class_tuples({bytes: str, bytearray: str, int: str})
    assert result[str] == (bytes, bytearray, int)


def test_mixed_grouping():
    result = generate_encoders_by_class_tuples({int: str, float: str, set: list})
    assert result[str] == (int, float)
    assert result[list] == (set,)


def test_returns_defaultdict_of_tuple():
    result = generate_encoders_by_class_tuples({int: str})
    assert isinstance(result, defaultdict)
    assert result["missing"] == ()


def test_values_are_tuples():
    result = generate_encoders_by_class_tuples({int: str, float: str})
    for value in result.values():
        assert isinstance(value, tuple)


def test_lambda_encoders_are_distinct_keys():
    a = lambda o: o  # noqa: E731
    b = lambda o: o  # noqa: E731
    result = generate_encoders_by_class_tuples({int: a, str: b})
    assert result[a] == (int,)
    assert result[b] == (str,)


def test_input_not_mutated():
    mapping = {int: str, float: str}
    generate_encoders_by_class_tuples(mapping)
    assert mapping == {int: str, float: str}


def test_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        generate_encoders_by_class_tuples(None)


def test_list_input_raises_attribute_error():
    with pytest.raises(AttributeError):
        generate_encoders_by_class_tuples([(int, str)])


def test_unhashable_encoder_raises_type_error():
    with pytest.raises(TypeError):
        generate_encoders_by_class_tuples({int: [str]})
