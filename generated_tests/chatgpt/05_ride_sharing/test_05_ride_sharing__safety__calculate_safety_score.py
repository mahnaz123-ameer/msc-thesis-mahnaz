from safety import calculate_safety_score
import asyncio
import inspect


def test_calculate_safety_score_case_1():
    result = calculate_safety_score(sos_count=3, deviation_count=3, total_rides=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_safety_score_case_2():
    result = calculate_safety_score(sos_count=0, deviation_count=3, total_rides=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_safety_score_case_3():
    result = calculate_safety_score(sos_count=1, deviation_count=3, total_rides=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_safety_score_case_4():
    result = calculate_safety_score(sos_count=10, deviation_count=3, total_rides=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_safety_score_case_5():
    result = calculate_safety_score(sos_count=100, deviation_count=3, total_rides=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
