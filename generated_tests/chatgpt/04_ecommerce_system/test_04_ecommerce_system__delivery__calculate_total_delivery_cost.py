from delivery import calculate_total_delivery_cost
import asyncio
import inspect


def test_calculate_total_delivery_cost_case_1():
    result = calculate_total_delivery_cost(deliveries={'DEL001': {'charge': 10}})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_total_delivery_cost_case_2():
    result = calculate_total_delivery_cost(deliveries={})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
