from fraud import is_amount_anomalous
import asyncio
import inspect


def test_is_amount_anomalous_case_1():
    result = is_amount_anomalous(amount=1000, account_average=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'








