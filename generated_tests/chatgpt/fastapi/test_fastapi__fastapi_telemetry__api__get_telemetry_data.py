from fastapi.telemetry._api import get_telemetry_data
import asyncio
import inspect


def test_get_telemetry_data_case_1():
    result = get_telemetry_data()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
