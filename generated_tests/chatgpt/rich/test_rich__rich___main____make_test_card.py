from rich.__main__ import make_test_card
import asyncio
import inspect


def test_make_test_card_case_1():
    result = make_test_card()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Table'
