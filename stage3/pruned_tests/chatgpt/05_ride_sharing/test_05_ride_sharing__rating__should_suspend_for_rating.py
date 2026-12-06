from rating import should_suspend_for_rating
import asyncio
import inspect


def test_should_suspend_for_rating_case_1():
    result = should_suspend_for_rating(avg_rating=4.5, total_ratings=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_should_suspend_for_rating_case_2():
    result = should_suspend_for_rating(avg_rating=0, total_ratings=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'






