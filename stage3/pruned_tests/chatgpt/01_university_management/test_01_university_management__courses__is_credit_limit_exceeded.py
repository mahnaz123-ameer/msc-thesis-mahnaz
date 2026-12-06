from courses import is_credit_limit_exceeded
import asyncio
import inspect


def test_is_credit_limit_exceeded_case_1():
    result = is_credit_limit_exceeded(total_credits=3)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'








