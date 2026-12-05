from inventory import calculate_reorder_quantity
import asyncio
import inspect


def test_calculate_reorder_quantity_case_1():
    result = calculate_reorder_quantity(current_stock=100, reorder_point=10, max_stock=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_reorder_quantity_case_2():
    result = calculate_reorder_quantity(current_stock=0, reorder_point=10, max_stock=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_reorder_quantity_case_3():
    result = calculate_reorder_quantity(current_stock=1, reorder_point=10, max_stock=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_reorder_quantity_case_4():
    result = calculate_reorder_quantity(current_stock=10, reorder_point=10, max_stock=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_reorder_quantity_case_5():
    result = calculate_reorder_quantity(current_stock=-1, reorder_point=10, max_stock=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
