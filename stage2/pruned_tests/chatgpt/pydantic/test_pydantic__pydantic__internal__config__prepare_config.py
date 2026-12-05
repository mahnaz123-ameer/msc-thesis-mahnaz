from pydantic._internal._config import prepare_config
import asyncio
import inspect


def test_prepare_config_case_1():
    result = prepare_config(config={})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'


def test_prepare_config_case_2():
    result = prepare_config(config=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'


def test_prepare_config_case_3():
    result = prepare_config(config={'key': 'value'})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'


def test_prepare_config_case_4():
    result = prepare_config(config={'__sample__': 1})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'
