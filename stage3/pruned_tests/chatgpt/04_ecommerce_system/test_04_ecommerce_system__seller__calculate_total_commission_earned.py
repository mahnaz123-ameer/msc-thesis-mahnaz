from seller import calculate_total_commission_earned
import asyncio
import inspect


def test_calculate_total_commission_earned_case_1():
    result = calculate_total_commission_earned(sellers=[], sales_records=[10, 20, 10], category='general')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_total_commission_earned_case_2():
    result = calculate_total_commission_earned(sellers=[1, 2, 3], sales_records=[10, 20, 10], category='general')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_total_commission_earned_case_3():
    result = calculate_total_commission_earned(sellers=['a', 'b'], sales_records=[10, 20, 10], category='general')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_total_commission_earned_case_4():
    result = calculate_total_commission_earned(sellers=[1], sales_records=[10, 20, 10], category='general')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_total_commission_earned_case_5():
    result = calculate_total_commission_earned(sellers=[], sales_records=[], category='general')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
