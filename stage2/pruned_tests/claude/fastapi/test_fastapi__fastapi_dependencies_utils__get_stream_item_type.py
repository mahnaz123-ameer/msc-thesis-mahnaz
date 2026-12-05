import collections.abc
import typing
from typing import Any, AsyncGenerator, AsyncIterable, AsyncIterator, Dict, Iterator, List, Optional

import pytest
from fastapi.dependencies.utils import get_stream_item_type


def test_async_iterator_typing():
    assert get_stream_item_type(AsyncIterator[str]) is str


def test_async_iterable_typing():
    assert get_stream_item_type(AsyncIterable[int]) is int


def test_async_generator_typing_returns_first_arg():
    assert get_stream_item_type(AsyncGenerator[bytes, None]) is bytes


def test_abc_async_iterator():
    assert get_stream_item_type(collections.abc.AsyncIterator[str]) is str


def test_abc_async_generator():
    assert get_stream_item_type(collections.abc.AsyncGenerator[dict, None]) is dict


def test_sync_iterator():
    assert get_stream_item_type(Iterator[str]) is str


def test_sync_generator():
    assert get_stream_item_type(typing.Generator[int, None, None]) is int


def test_nested_item_type():
    result = get_stream_item_type(AsyncIterator[List[int]])
    assert result == List[int]


def test_bare_async_iterator_returns_any():
    assert get_stream_item_type(AsyncIterator) is Any


def test_plain_type_returns_none():
    assert get_stream_item_type(int) is None


def test_str_returns_none():
    assert get_stream_item_type(str) is None


def test_list_returns_none():
    assert get_stream_item_type(List[int]) is None
    assert get_stream_item_type(list[int]) is None


def test_dict_returns_none():
    assert get_stream_item_type(Dict[str, int]) is None


def test_optional_returns_none():
    assert get_stream_item_type(Optional[int]) is None


def test_none_returns_none():
    assert get_stream_item_type(None) is None


def test_any_returns_none():
    assert get_stream_item_type(Any) is None


def test_non_type_value_returns_none():
    assert get_stream_item_type(42) is None
    assert get_stream_item_type("AsyncIterator[str]") is None
