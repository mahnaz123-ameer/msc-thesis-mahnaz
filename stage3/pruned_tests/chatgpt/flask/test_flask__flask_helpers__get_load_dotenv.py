from flask.helpers import get_load_dotenv
import asyncio
import inspect


def test_get_load_dotenv_case_1():
    result = get_load_dotenv()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_get_load_dotenv_case_2():
    result = get_load_dotenv(default=False)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
