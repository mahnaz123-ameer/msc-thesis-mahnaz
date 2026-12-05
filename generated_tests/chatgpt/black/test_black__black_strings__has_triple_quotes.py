from black.strings import has_triple_quotes
import asyncio
import inspect


def test_has_triple_quotes_case_1():
    result = has_triple_quotes(string='hello world')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_triple_quotes_case_2():
    result = has_triple_quotes(string='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_triple_quotes_case_3():
    result = has_triple_quotes(string='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
