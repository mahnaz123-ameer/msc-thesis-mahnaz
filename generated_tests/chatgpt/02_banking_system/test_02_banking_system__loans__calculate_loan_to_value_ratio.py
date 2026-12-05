from loans import calculate_loan_to_value_ratio
import asyncio
import inspect


def test_calculate_loan_to_value_ratio_case_1():
    result = calculate_loan_to_value_ratio(loan_amount=1000, asset_value=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_loan_to_value_ratio_case_2():
    result = calculate_loan_to_value_ratio(loan_amount=0, asset_value=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_loan_to_value_ratio_case_3():
    result = calculate_loan_to_value_ratio(loan_amount=1, asset_value=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_loan_to_value_ratio_case_4():
    result = calculate_loan_to_value_ratio(loan_amount=10, asset_value=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_loan_to_value_ratio_case_5():
    result = calculate_loan_to_value_ratio(loan_amount=100, asset_value=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'
