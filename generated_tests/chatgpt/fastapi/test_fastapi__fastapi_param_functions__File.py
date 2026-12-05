from fastapi.param_functions import File
import asyncio
import inspect


def test_File_case_1():
    result = File()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'File'


def test_File_case_2():
    result = File(media_type='standard')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'File'


def test_File_case_3():
    result = File(media_type='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'File'


def test_File_case_4():
    result = File(media_type='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'File'


def test_File_case_5():
    result = File(alias='upload')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'File'
