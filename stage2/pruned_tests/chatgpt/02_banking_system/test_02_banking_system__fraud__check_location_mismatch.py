from fraud import check_location_mismatch
import asyncio
import inspect


def test_check_location_mismatch_case_1():
    result = check_location_mismatch(last_country='sample', current_country='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_location_mismatch_case_2():
    result = check_location_mismatch(last_country='', current_country='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_location_mismatch_case_3():
    result = check_location_mismatch(last_country='__missing__', current_country='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_location_mismatch_case_4():
    result = check_location_mismatch(last_country='sample', current_country='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_location_mismatch_case_5():
    result = check_location_mismatch(last_country='sample', current_country='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
