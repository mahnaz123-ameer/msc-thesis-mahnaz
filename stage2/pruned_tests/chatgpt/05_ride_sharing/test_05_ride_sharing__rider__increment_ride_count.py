from rider import increment_ride_count
import asyncio
import inspect


def test_increment_ride_count_case_1():
    result = increment_ride_count(riders={'RID001': {'total_rides': 11}}, rider_id='RID001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_increment_ride_count_case_2():
    result = increment_ride_count(riders={}, rider_id='RID001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_increment_ride_count_case_3():
    result = increment_ride_count(riders={'RID001': {'total_rides': 11}}, rider_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_increment_ride_count_case_4():
    result = increment_ride_count(riders={'RID001': {'total_rides': 11}}, rider_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
