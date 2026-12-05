from typing import List, Optional

import pytest
from fastapi import Header, Query
from fastapi.dependencies.utils import get_dependant
from starlette.datastructures import Headers, QueryParams

from fastapi.dependencies.utils import request_params_to_args


def _query_fields(func):
    return get_dependant(path="/", call=func).query_params


def _header_fields(func):
    return get_dependant(path="/", call=func).header_params


def test_empty_fields_returns_empty():
    values, errors = request_params_to_args([], {"a": "1"})
    assert values == {}
    assert errors == []


def test_required_int_query_valid():
    def endpoint(q: int):
        pass

    values, errors = request_params_to_args(_query_fields(endpoint), QueryParams("q=5"))
    assert errors == []
    assert values == {"q": 5}


def test_required_query_missing_produces_error():
    def endpoint(q: int):
        pass

    values, errors = request_params_to_args(_query_fields(endpoint), QueryParams(""))
    assert values == {}
    assert len(errors) == 1
    assert errors[0]["type"] == "missing"
    assert tuple(errors[0]["loc"]) == ("query", "q")


def test_invalid_int_produces_error():
    def endpoint(q: int):
        pass

    values, errors = request_params_to_args(_query_fields(endpoint), QueryParams("q=abc"))
    assert "q" not in values
    assert len(errors) == 1
    assert tuple(errors[0]["loc"]) == ("query", "q")


def test_optional_with_default():
    def endpoint(q: Optional[str] = None, n: int = 3):
        pass

    values, errors = request_params_to_args(_query_fields(endpoint), QueryParams(""))
    assert errors == []
    assert values == {"q": None, "n": 3}


def test_plain_dict_received_params():
    def endpoint(name: str):
        pass

    values, errors = request_params_to_args(_query_fields(endpoint), {"name": "bob"})
    assert errors == []
    assert values == {"name": "bob"}


def test_list_query_param_multiple_values():
    def endpoint(tags: List[str] = Query(default=[])):
        pass

    values, errors = request_params_to_args(
        _query_fields(endpoint), QueryParams("tags=a&tags=b")
    )
    assert errors == []
    assert values == {"tags": ["a", "b"]}


def test_alias_used():
    def endpoint(item_id: int = Query(alias="item-id")):
        pass

    values, errors = request_params_to_args(
        _query_fields(endpoint), QueryParams("item-id=7")
    )
    assert errors == []
    assert values == {"item_id": 7}


def test_alias_missing_error_uses_alias_loc():
    def endpoint(item_id: int = Query(alias="item-id")):
        pass

    values, errors = request_params_to_args(_query_fields(endpoint), QueryParams(""))
    assert len(errors) == 1
    assert tuple(errors[0]["loc"]) == ("query", "item-id")


def test_header_underscore_conversion():
    def endpoint(user_agent: str = Header()):
        pass

    values, errors = request_params_to_args(
        _header_fields(endpoint), Headers({"user-agent": "pytest"})
    )
    assert errors == []
    assert values == {"user_agent": "pytest"}


def test_multiple_fields_partial_errors():
    def endpoint(a: int, b: int, c: str = "x"):
        pass

    values, errors = request_params_to_args(_query_fields(endpoint), QueryParams("a=1&b=bad"))
    assert values == {"a": 1, "c": "x"}
    assert len(errors) == 1
    assert tuple(errors[0]["loc"]) == ("query", "b")


def test_validation_constraint_error():
    def endpoint(n: int = Query(ge=10)):
        pass

    values, errors = request_params_to_args(_query_fields(endpoint), QueryParams("n=3"))
    assert values == {}
    assert len(errors) == 1


def test_returns_tuple_types():
    def endpoint(q: str = "d"):
        pass

    result = request_params_to_args(_query_fields(endpoint), {})
    assert isinstance(result, tuple)
    assert isinstance(result[0], dict)
    assert isinstance(result[1], list)
