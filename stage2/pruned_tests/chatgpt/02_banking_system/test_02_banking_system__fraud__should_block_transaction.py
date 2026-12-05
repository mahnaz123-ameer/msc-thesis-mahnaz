from fraud import should_block_transaction
import asyncio
import inspect


def test_should_block_transaction_case_1():
    result = should_block_transaction(risk_score=85)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_should_block_transaction_case_2():
    result = should_block_transaction(risk_score=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_should_block_transaction_case_3():
    result = should_block_transaction(risk_score=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_should_block_transaction_case_4():
    result = should_block_transaction(risk_score=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_should_block_transaction_case_5():
    result = should_block_transaction(risk_score=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
