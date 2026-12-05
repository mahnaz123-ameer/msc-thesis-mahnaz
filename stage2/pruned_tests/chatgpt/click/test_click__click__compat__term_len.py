from click._compat import term_len
import asyncio
import inspect


def test_term_len_case_1():
    result = term_len(x='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_term_len_case_2():
    result = term_len(x='hello')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_term_len_case_3():
    result = term_len(x='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
