from doctor import reactivate_doctor
import asyncio
import inspect


def test_reactivate_doctor_case_1():
    result = reactivate_doctor(doctors={'DOC001': {'active': True}}, doctor_id='DOC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_reactivate_doctor_case_2():
    result = reactivate_doctor(doctors={}, doctor_id='DOC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_reactivate_doctor_case_3():
    result = reactivate_doctor(doctors={'DOC001': {'active': True}}, doctor_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_reactivate_doctor_case_4():
    result = reactivate_doctor(doctors={'DOC001': {'active': True}}, doctor_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
