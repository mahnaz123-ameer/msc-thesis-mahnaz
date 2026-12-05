from rich.console import get_windows_console_features
import asyncio
import inspect


def test_get_windows_console_features_case_1():
    result = get_windows_console_features()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'WindowsConsoleFeatures'
