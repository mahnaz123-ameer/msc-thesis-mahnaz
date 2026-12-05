from black.nodes import make_simple_prefix
import asyncio
import inspect


def test_make_simple_prefix_case_1():
    result = make_simple_prefix(nl_count=3, form_feed=True)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_make_simple_prefix_case_2():
    result = make_simple_prefix(nl_count=0, form_feed=True)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_make_simple_prefix_case_3():
    result = make_simple_prefix(nl_count=1, form_feed=True)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_make_simple_prefix_case_4():
    result = make_simple_prefix(nl_count=10, form_feed=True)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_make_simple_prefix_case_5():
    result = make_simple_prefix(nl_count=100, form_feed=True)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'
