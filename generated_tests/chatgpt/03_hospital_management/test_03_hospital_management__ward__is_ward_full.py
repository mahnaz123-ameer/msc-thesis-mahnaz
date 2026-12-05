from ward import is_ward_full
import asyncio
import inspect


def test_is_ward_full_case_1():
    result = is_ward_full(wards={'WAR001': {'occupied_beds': 10, 'total_beds': 10}}, ward_id='WAR001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_ward_full_case_2():
    result = is_ward_full(wards={}, ward_id='WAR001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_ward_full_case_3():
    result = is_ward_full(wards={'WAR001': {'occupied_beds': 10, 'total_beds': 10}}, ward_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_ward_full_case_4():
    result = is_ward_full(wards={'WAR001': {'occupied_beds': 10, 'total_beds': 10}}, ward_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
