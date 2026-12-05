from transactions import generate_statement_summary
import asyncio
import inspect


def test_generate_statement_summary_case_1():
    result = generate_statement_summary(history={'ACC001': [{'amount': 1000, 'type': 'deposit'}]}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'


def test_generate_statement_summary_case_2():
    result = generate_statement_summary(history={}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'


def test_generate_statement_summary_case_3():
    result = generate_statement_summary(history={'ACC001': [{'amount': 1000, 'type': 'deposit'}]}, account_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'


def test_generate_statement_summary_case_4():
    result = generate_statement_summary(history={'ACC001': [{'amount': 1000, 'type': 'deposit'}]}, account_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'
