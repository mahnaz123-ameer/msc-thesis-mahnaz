from patient import update_phone
import asyncio
import inspect


def test_update_phone_case_1():
    result = update_phone(patients={'PAT001': {'phone': ''}}, patient_id='PAT001', new_phone='01700000000')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_update_phone_case_2():
    result = update_phone(patients={}, patient_id='PAT001', new_phone='01700000000')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_update_phone_case_3():
    result = update_phone(patients={'PAT001': {'phone': ''}}, patient_id='', new_phone='01700000000')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_update_phone_case_4():
    result = update_phone(patients={'PAT001': {'phone': ''}}, patient_id='__missing__', new_phone='01700000000')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_update_phone_case_5():
    result = update_phone(patients={'PAT001': {'phone': ''}}, patient_id='PAT001', new_phone='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
