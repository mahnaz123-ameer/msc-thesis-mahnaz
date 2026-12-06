from examination import calculate_retake_fee
import asyncio
import inspect


def test_calculate_retake_fee_case_1():
    result = calculate_retake_fee(original_fee=50, retake_number=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'








