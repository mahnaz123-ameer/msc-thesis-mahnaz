from requests.utils import dict_to_sequence
import asyncio
import inspect


def test_dict_to_sequence_case_1():
    result = dict_to_sequence(d=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_dict_to_sequence_case_2():
    result = dict_to_sequence(d=[1, 2, 3])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_dict_to_sequence_case_3():
    result = dict_to_sequence(d=['a', 'b'])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_dict_to_sequence_case_4():
    result = dict_to_sequence(d=[1])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'
