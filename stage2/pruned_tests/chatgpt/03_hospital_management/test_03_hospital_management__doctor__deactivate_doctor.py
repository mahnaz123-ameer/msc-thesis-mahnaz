from doctor import deactivate_doctor
import asyncio
import inspect


def test_deactivate_doctor_case_1():
    result = deactivate_doctor(doctors={'DOC001': {'active': False}}, doctor_id='DOC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_deactivate_doctor_case_2():
    result = deactivate_doctor(doctors={}, doctor_id='DOC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_deactivate_doctor_case_3():
    result = deactivate_doctor(doctors={'DOC001': {'active': False}}, doctor_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_deactivate_doctor_case_4():
    result = deactivate_doctor(doctors={'DOC001': {'active': False}}, doctor_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
