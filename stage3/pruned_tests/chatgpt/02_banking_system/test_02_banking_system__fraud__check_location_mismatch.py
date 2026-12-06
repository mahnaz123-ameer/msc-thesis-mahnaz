from fraud import check_location_mismatch
import asyncio
import inspect


def test_check_location_mismatch_case_1():
    result = check_location_mismatch(last_country='sample', current_country='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'








