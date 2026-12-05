from safety import stop_trip_sharing
import asyncio
import inspect


def test_stop_trip_sharing_case_1():
    result = stop_trip_sharing(trips_shared={'RID001': {'active': False}}, ride_id='RID001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_stop_trip_sharing_case_2():
    result = stop_trip_sharing(trips_shared={}, ride_id='RID001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_stop_trip_sharing_case_3():
    result = stop_trip_sharing(trips_shared={'RID001': {'active': False}}, ride_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_stop_trip_sharing_case_4():
    result = stop_trip_sharing(trips_shared={'RID001': {'active': False}}, ride_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
