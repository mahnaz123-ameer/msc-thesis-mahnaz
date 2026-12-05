from doctor import is_doctor_active
import asyncio
import inspect


def test_is_doctor_active_case_1():
    result = is_doctor_active(doctors={'DOC001': {'active': 'sample'}}, doctor_id='DOC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_is_doctor_active_case_2():
    result = is_doctor_active(doctors={}, doctor_id='DOC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_doctor_active_case_3():
    result = is_doctor_active(doctors={'DOC001': {'active': 'sample'}}, doctor_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_doctor_active_case_4():
    result = is_doctor_active(doctors={'DOC001': {'active': 'sample'}}, doctor_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
