from rich.console import detect_legacy_windows
import asyncio
import inspect


def test_detect_legacy_windows_case_1():
    result = detect_legacy_windows()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
