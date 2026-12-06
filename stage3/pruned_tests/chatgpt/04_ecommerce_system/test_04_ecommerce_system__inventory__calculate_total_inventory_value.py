from inventory import calculate_total_inventory_value
import asyncio
import inspect


def test_calculate_total_inventory_value_case_1():
    result = calculate_total_inventory_value(inventory={'PRO001': {}}, costs={'COS001': 250})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_total_inventory_value_case_2():
    result = calculate_total_inventory_value(inventory={}, costs={'COS001': 250})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_total_inventory_value_case_3():
    result = calculate_total_inventory_value(inventory={'PRO001': {}}, costs={})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
