from black.trans import fstring_contains_expr
import asyncio
import inspect


def test_fstring_contains_expr_case_1():
    result = fstring_contains_expr(s='hello world')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_fstring_contains_expr_case_2():
    result = fstring_contains_expr(s='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_fstring_contains_expr_case_3():
    result = fstring_contains_expr(s='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
