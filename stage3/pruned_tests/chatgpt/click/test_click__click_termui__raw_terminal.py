from click.termui import raw_terminal
import asyncio
import inspect


def test_raw_terminal_case_1():
    result = raw_terminal()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_GeneratorContextManager'
