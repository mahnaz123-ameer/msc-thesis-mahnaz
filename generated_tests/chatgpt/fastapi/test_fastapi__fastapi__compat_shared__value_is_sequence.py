from fastapi._compat.shared import value_is_sequence
import asyncio
import inspect


def test_value_is_sequence_case_1():
    result = value_is_sequence(value=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
