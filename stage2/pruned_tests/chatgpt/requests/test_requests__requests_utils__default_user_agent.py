from requests.utils import default_user_agent
import asyncio
import inspect


def test_default_user_agent_case_1():
    result = default_user_agent()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_default_user_agent_case_2():
    result = default_user_agent(name='Alice')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_default_user_agent_case_3():
    result = default_user_agent(name='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_default_user_agent_case_4():
    result = default_user_agent(name='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'
