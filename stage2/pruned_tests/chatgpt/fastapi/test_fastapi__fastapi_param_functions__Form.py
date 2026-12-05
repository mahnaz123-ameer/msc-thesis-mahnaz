from fastapi.param_functions import Form
import asyncio
import inspect


def test_Form_case_1():
    result = Form()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Form'


def test_Form_case_2():
    result = Form(media_type='application/x-www-form-urlencoded; charset=utf-8')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Form'


def test_Form_case_3():
    result = Form(media_type='multipart/form-data')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Form'


def test_Form_case_4():
    result = Form(media_type='standard')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Form'


def test_Form_case_5():
    result = Form(media_type='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Form'
