from safety import is_driver_safe_to_operate
import asyncio
import inspect


def test_is_driver_safe_to_operate_case_1():
    result = is_driver_safe_to_operate(safety_score=85)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'








