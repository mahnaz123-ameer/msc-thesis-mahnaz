from ward import calculate_hospital_occupancy_rate
import asyncio
import inspect


def test_calculate_hospital_occupancy_rate_case_1():
    result = calculate_hospital_occupancy_rate(wards={'WAR001': {'total_beds': 10, 'active': True, 'occupied_beds': 10}})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_hospital_occupancy_rate_case_2():
    result = calculate_hospital_occupancy_rate(wards={})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'
