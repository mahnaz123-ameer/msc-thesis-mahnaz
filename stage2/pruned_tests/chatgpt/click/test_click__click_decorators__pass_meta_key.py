from click.decorators import pass_meta_key
import asyncio
import inspect


def test_pass_meta_key_case_1():
    result = pass_meta_key(key='value')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'


def test_pass_meta_key_case_2():
    result = pass_meta_key(key='key1')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'


def test_pass_meta_key_case_3():
    result = pass_meta_key(key='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'


def test_pass_meta_key_case_4():
    result = pass_meta_key(key='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'


def test_pass_meta_key_case_5():
    result = pass_meta_key(key='value', doc_description='the test value')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'
