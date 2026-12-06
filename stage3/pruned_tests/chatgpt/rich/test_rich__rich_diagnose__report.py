from rich.diagnose import report
import asyncio
import inspect


def test_report_case_1():
    result = report()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
