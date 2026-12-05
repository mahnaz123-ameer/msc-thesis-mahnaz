from ward import calculate_total_occupied_beds
import asyncio
import inspect


def test_calculate_total_occupied_beds_case_1():
    result = calculate_total_occupied_beds(wards={'WAR001': {'occupied_beds': 10}})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_total_occupied_beds_case_2():
    result = calculate_total_occupied_beds(wards={})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
