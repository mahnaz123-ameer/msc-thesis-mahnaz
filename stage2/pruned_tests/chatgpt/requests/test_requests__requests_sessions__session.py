from requests.sessions import session
import asyncio
import inspect


def test_session_case_1():
    result = session()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Session'
