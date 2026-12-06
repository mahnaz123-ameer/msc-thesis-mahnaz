from transactions import is_suspicious_transaction
import asyncio
import inspect


def test_is_suspicious_transaction_case_1():
    result = is_suspicious_transaction(amount=1000, account_avg=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'








