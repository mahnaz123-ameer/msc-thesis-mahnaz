from click.decorators import pass_meta_key
import asyncio
import inspect


def test_pass_meta_key_case_1():
    result = pass_meta_key(key='value')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'








def test_pass_meta_key_case_5():
    result = pass_meta_key(key='value', doc_description='the test value')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'
