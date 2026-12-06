from fraud import should_block_transaction
import asyncio
import inspect


def test_should_block_transaction_case_1():
    result = should_block_transaction(risk_score=85)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'








