from interest import calculate_fd_interest_earned
import asyncio
import inspect


def test_calculate_fd_interest_earned_case_1():
    result = calculate_fd_interest_earned(principal=10000, annual_rate_percent=10, years=2)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_fd_interest_earned_case_2():
    result = calculate_fd_interest_earned(principal=0, annual_rate_percent=10, years=2)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_calculate_fd_interest_earned_case_3():
    result = calculate_fd_interest_earned(principal=1, annual_rate_percent=10, years=2)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_fd_interest_earned_case_4():
    result = calculate_fd_interest_earned(principal=10, annual_rate_percent=10, years=2)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_fd_interest_earned_case_5():
    result = calculate_fd_interest_earned(principal=100, annual_rate_percent=10, years=2)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'
