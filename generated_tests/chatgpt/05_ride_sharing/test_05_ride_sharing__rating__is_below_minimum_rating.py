from rating import is_below_minimum_rating
import asyncio
import inspect


def test_is_below_minimum_rating_case_1():
    result = is_below_minimum_rating(ratings={'RAT001': {'score': 85, 'to_id': 'TO001', 'type': 'standard'}}, user_id='USE001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_below_minimum_rating_case_2():
    result = is_below_minimum_rating(ratings={}, user_id='USE001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_below_minimum_rating_case_3():
    result = is_below_minimum_rating(ratings={'RAT001': {'score': 85, 'to_id': 'TO001', 'type': 'standard'}}, user_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_below_minimum_rating_case_4():
    result = is_below_minimum_rating(ratings={'RAT001': {'score': 85, 'to_id': 'TO001', 'type': 'standard'}}, user_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_below_minimum_rating_case_5():
    result = is_below_minimum_rating(ratings={'RAT001': {'score': 85, 'to_id': 'TO001', 'type': 'standard'}}, user_id='USE001', user_type='standard')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
