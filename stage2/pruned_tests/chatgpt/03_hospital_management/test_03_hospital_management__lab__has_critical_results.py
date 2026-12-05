from lab import has_critical_results
import asyncio
import inspect


def test_has_critical_results_case_1():
    result = has_critical_results(lab_orders={'ORD001': {'results': {'key1': {'is_normal': True}}}}, order_id='ORD001', critical_tests=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_critical_results_case_2():
    result = has_critical_results(lab_orders={}, order_id='ORD001', critical_tests=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_critical_results_case_3():
    result = has_critical_results(lab_orders={'ORD001': {'results': {'key1': {'is_normal': True}}}}, order_id='', critical_tests=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_critical_results_case_4():
    result = has_critical_results(lab_orders={'ORD001': {'results': {'key1': {'is_normal': True}}}}, order_id='__missing__', critical_tests=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_critical_results_case_5():
    result = has_critical_results(lab_orders={'ORD001': {'results': {'key1': {'is_normal': True}}}}, order_id='ORD001', critical_tests=[1, 2, 3])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
