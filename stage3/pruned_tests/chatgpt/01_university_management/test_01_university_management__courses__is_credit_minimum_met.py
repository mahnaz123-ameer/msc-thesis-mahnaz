from courses import is_credit_minimum_met
import asyncio
import inspect


def test_is_credit_minimum_met_case_1():
    result = is_credit_minimum_met(total_credits=3)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'








