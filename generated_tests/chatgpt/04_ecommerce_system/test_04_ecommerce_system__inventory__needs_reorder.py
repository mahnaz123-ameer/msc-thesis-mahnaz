from inventory import needs_reorder
import asyncio
import inspect


def test_needs_reorder_case_1():
    result = needs_reorder(current_stock=100, reorder_point=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_needs_reorder_case_2():
    result = needs_reorder(current_stock=0, reorder_point=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_needs_reorder_case_3():
    result = needs_reorder(current_stock=1, reorder_point=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_needs_reorder_case_4():
    result = needs_reorder(current_stock=10, reorder_point=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_needs_reorder_case_5():
    result = needs_reorder(current_stock=-1, reorder_point=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
