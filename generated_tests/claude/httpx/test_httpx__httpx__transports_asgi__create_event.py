import asyncio

import pytest
from httpx._transports.asgi import create_event


def test_create_event_outside_event_loop_returns_asyncio_event():
    event = create_event()
    assert isinstance(event, asyncio.Event)


def test_create_event_initially_not_set():
    event = create_event()
    assert not event.is_set()


def test_create_event_can_be_set():
    event = create_event()
    event.set()
    assert event.is_set()


def test_create_event_can_be_cleared():
    event = create_event()
    event.set()
    event.clear()
    assert not event.is_set()


def test_create_event_returns_new_instance_each_call():
    a = create_event()
    b = create_event()
    assert a is not b
    a.set()
    assert not b.is_set()


def test_create_event_inside_asyncio_loop_returns_asyncio_event():
    async def main():
        return create_event()

    event = asyncio.run(main())
    assert isinstance(event, asyncio.Event)


def test_create_event_wait_returns_after_set():
    async def main():
        event = create_event()

        async def setter():
            await asyncio.sleep(0.01)
            event.set()

        task = asyncio.ensure_future(setter())
        await asyncio.wait_for(event.wait(), timeout=1.0)
        await task
        return event.is_set()

    assert asyncio.run(main()) is True


def test_create_event_wait_times_out_if_never_set():
    async def main():
        event = create_event()
        with pytest.raises(asyncio.TimeoutError):
            await asyncio.wait_for(event.wait(), timeout=0.01)

    asyncio.run(main())


def test_create_event_already_set_wait_returns_immediately():
    async def main():
        event = create_event()
        event.set()
        result = await asyncio.wait_for(event.wait(), timeout=0.5)
        return result

    assert asyncio.run(main()) is True


def test_create_event_rejects_arguments():
    with pytest.raises(TypeError):
        create_event("unexpected")
