from black import re_compile_maybe_verbose
import asyncio
import inspect


def test_re_compile_maybe_verbose_case_1():
    result = re_compile_maybe_verbose(regex='^a.*')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Pattern'


def test_re_compile_maybe_verbose_case_2():
    result = re_compile_maybe_verbose(regex='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Pattern'


def test_re_compile_maybe_verbose_case_3():
    result = re_compile_maybe_verbose(regex='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Pattern'
