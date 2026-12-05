from ward import get_patients_in_ward
import asyncio
import inspect


def test_get_patients_in_ward_case_1():
    result = get_patients_in_ward(wards={'WAR001': {'patients': []}}, ward_id='WAR001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_patients_in_ward_case_2():
    result = get_patients_in_ward(wards={}, ward_id='WAR001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_patients_in_ward_case_3():
    result = get_patients_in_ward(wards={'WAR001': {'patients': []}}, ward_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_patients_in_ward_case_4():
    result = get_patients_in_ward(wards={'WAR001': {'patients': []}}, ward_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'
