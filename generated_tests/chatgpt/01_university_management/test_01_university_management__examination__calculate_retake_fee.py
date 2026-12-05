from examination import calculate_retake_fee
import asyncio
import inspect


def test_calculate_retake_fee_case_1():
    result = calculate_retake_fee(original_fee=50, retake_number=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_retake_fee_case_2():
    result = calculate_retake_fee(original_fee=0, retake_number=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_retake_fee_case_3():
    result = calculate_retake_fee(original_fee=1, retake_number=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_retake_fee_case_4():
    result = calculate_retake_fee(original_fee=10, retake_number=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_retake_fee_case_5():
    result = calculate_retake_fee(original_fee=100, retake_number=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
