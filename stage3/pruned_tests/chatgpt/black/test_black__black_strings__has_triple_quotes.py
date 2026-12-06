from black.strings import has_triple_quotes
import asyncio
import inspect


def test_has_triple_quotes_case_1():
    result = has_triple_quotes(string='hello world')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'




