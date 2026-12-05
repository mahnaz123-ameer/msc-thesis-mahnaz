from ward import get_available_beds
import asyncio
import inspect


def test_get_available_beds_case_1():
    result = get_available_beds(wards={'WAR001': {'total_beds': 10, 'occupied_beds': 10}}, ward_id='WAR001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_available_beds_case_2():
    result = get_available_beds(wards={}, ward_id='WAR001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_available_beds_case_3():
    result = get_available_beds(wards={'WAR001': {'total_beds': 10, 'occupied_beds': 10}}, ward_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_available_beds_case_4():
    result = get_available_beds(wards={'WAR001': {'total_beds': 10, 'occupied_beds': 10}}, ward_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
