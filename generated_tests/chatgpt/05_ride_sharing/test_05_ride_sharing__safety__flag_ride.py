from safety import flag_ride
import asyncio
import inspect


def test_flag_ride_case_1():
    result = flag_ride(flagged_rides={'RID001': {'reason': '', 'flagged_by': 'sample', 'reviewed': False}, '__missing__': {'reason': 'Requested by user', 'flagged_by': 'sample', 'reviewed': False}}, ride_id='RID001', reason='Requested by user', flagged_by='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_flag_ride_case_2():
    result = flag_ride(flagged_rides={'__sample__': 1, 'RID001': {'reason': 'Requested by user', 'flagged_by': 'sample', 'reviewed': False}}, ride_id='RID001', reason='Requested by user', flagged_by='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_flag_ride_case_3():
    result = flag_ride(flagged_rides={'RID001': {'reason': '', 'flagged_by': 'sample', 'reviewed': False}, '__missing__': {'reason': 'Requested by user', 'flagged_by': 'sample', 'reviewed': False}}, ride_id='', reason='Requested by user', flagged_by='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_flag_ride_case_4():
    result = flag_ride(flagged_rides={'RID001': {'reason': '', 'flagged_by': 'sample', 'reviewed': False}, '__missing__': {'reason': 'Requested by user', 'flagged_by': 'sample', 'reviewed': False}}, ride_id='__missing__', reason='Requested by user', flagged_by='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_flag_ride_case_5():
    result = flag_ride(flagged_rides={'RID001': {'reason': '', 'flagged_by': 'sample', 'reviewed': False}, '__missing__': {'reason': 'Requested by user', 'flagged_by': 'sample', 'reviewed': False}}, ride_id='RID001', reason='', flagged_by='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
