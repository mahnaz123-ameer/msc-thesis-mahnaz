from click.core import iter_params_for_processing
import asyncio
import inspect


def test_iter_params_for_processing_case_1():
    result = iter_params_for_processing(invocation_order=[], declaration_order=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_iter_params_for_processing_case_2():
    result = iter_params_for_processing(invocation_order=[1, 2, 3], declaration_order=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_iter_params_for_processing_case_3():
    result = iter_params_for_processing(invocation_order=['a', 'b'], declaration_order=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_iter_params_for_processing_case_4():
    result = iter_params_for_processing(invocation_order=[1], declaration_order=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'
