from pydantic.types import constr
import asyncio
import inspect


def test_constr_case_1():
    result = constr()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_AnnotatedAlias'


def test_constr_case_2():
    result = constr(strip_whitespace=False)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_AnnotatedAlias'


def test_constr_case_3():
    result = constr(strip_whitespace=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_AnnotatedAlias'


def test_constr_case_4():
    result = constr(to_upper=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_AnnotatedAlias'


def test_constr_case_5():
    result = constr(to_upper=False)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_AnnotatedAlias'
