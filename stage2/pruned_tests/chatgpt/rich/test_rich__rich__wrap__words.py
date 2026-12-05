from rich._wrap import words
import asyncio
import inspect


def test_words_case_1():
    result = words(text='hello world')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'generator'


def test_words_case_2():
    result = words(text='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'generator'


def test_words_case_3():
    result = words(text='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'generator'
