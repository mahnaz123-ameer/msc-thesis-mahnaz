import asyncio
import sys
import pytest
from httpx._transports.asgi import create_event


def test_create_event_default_asyncio(monkeypatch):
    """
    Test that create_event returns an asyncio.Event when trio is not running.
    """
    # Ensure is_running_trio returns False
    monkeypatch.setattr("httpx._transports.asgi.is_running_trio", lambda: False)

    event = create_event()
    assert isinstance(event, asyncio.Event)


def test_create_event_trio(monkeypatch):
    """
    Test that create_event returns a trio.Event when trio is running,
    by mocking trio and is_running_trio.
    """
    # Ensure is_running_trio returns True
    monkeypatch.setattr("httpx._transports.asgi.is_running_trio", lambda: True)

    # Mock the trio module so the test doesn't actually require the 'trio' package to be installed
    class MockTrioEvent:
        pass

    class MockTrio:
        Event = MockTrioEvent

    monkeypatch.setitem(sys.modules, "trio", MockTrio)

    event = create_event()
    # Check against the mock class name/type
    assert type(event).__name__ == "MockTrioEvent"
