from interest import calculate_net_interest
import asyncio
import inspect


def test_calculate_net_interest_case_1():
    result = calculate_net_interest(interest_earned=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_net_interest_case_2():
    result = calculate_net_interest(interest_earned=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_net_interest_case_3():
    result = calculate_net_interest(interest_earned=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_net_interest_case_4():
    result = calculate_net_interest(interest_earned=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_net_interest_case_5():
    result = calculate_net_interest(interest_earned=-1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
