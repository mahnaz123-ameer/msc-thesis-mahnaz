from collections.abc import AsyncGenerator, AsyncIterable, AsyncIterator, Generator, Iterable, Iterator
import typing
from typing import Any
import pytest
from fastapi.dependencies.utils import get_stream_item_type


def test_get_stream_item_type_sync_iterables():
    assert get_stream_item_type(Iterable[int]) is int
    assert get_stream_item_type(Iterator[str]) is str
    assert get_stream_item_type(Generator[bytes, None, None]) is bytes


def test_get_stream_item_type_async_iterables():
    assert get_stream_item_type(AsyncIterable[dict]) is dict
    assert get_stream_item_type(AsyncIterator[float]) is float
    assert get_stream_item_type(AsyncGenerator[int, None]) is int


def test_get_stream_item_type_bare_origin_returns_any():
    assert get_stream_item_type(typing.Iterable) is Any
    assert get_stream_item_type(Iterable) is None


def test_get_stream_item_type_non_stream_returns_none():
    assert get_stream_item_type(list[int]) is None
    assert get_stream_item_type(int) is None
    assert get_stream_item_type(None) is None
