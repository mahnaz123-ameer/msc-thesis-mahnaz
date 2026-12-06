from httpx._transports.asgi import create_event
import asyncio
import inspect


def test_create_event_case_1():
    result = create_event()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Event'
