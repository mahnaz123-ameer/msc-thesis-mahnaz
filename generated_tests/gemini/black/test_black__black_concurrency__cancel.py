import asyncio
from typing import Iterable
from unittest.mock import patch
import pytest

from black.concurrency import cancel


@pytest.mark.asyncio
async def test_cancel_normal_tasks() -> None:
    """Test that cancel successfully cancels a collection of active tasks."""
    async def dummy_coro() -> None:
        await asyncio.sleep(10)

    loop = asyncio.get_running_loop()
    task1 = loop.create_task(dummy_coro())
    task2 = loop.create_task(dummy_coro())

    tasks = [task1, task2]

    with patch("black.concurrency.err") as mock_err:
        cancel(tasks)
        mock_err.assert_called_once_with("Aborting...")

    assert task1.cancelled()
    assert task2.cancelled()

    # Clean up tasks to prevent warnings
    for task in tasks:
        try:
            await task
        except asyncio.CancelledError:
            pass


@pytest.mark.asyncio
async def test_cancel_empty_iterable() -> None:
    """Test that cancel handles an empty iterable of tasks without error."""
    tasks: Iterable[asyncio.Future[Any]] = []

    with patch("black.concurrency.err") as mock_err:
        cancel(tasks)
        mock_err.assert_called_once_with("Aborting...")


@pytest.mark.asyncio
async def test_cancel_already_done_task() -> None:
    """Test that cancel behaves correctly when a task is already completed."""
    async def dummy_coro() -> None:
        return

    task = asyncio.create_task(dummy_coro())
    await task  # Ensure it's done

    with patch("black.concurrency.err") as mock_err:
        cancel([task])
        mock_err.assert_called_once_with("Aborting...")

    # Already done tasks might return False for cancelled() depending on asyncio implementation,
    # but the important part is that cancel() doesn't raise an exception.
    assert task.done()


def test_cancel_invalid_input_type() -> None:
    """Test that passing non-iterable or invalid objects raises an appropriate exception."""
    with pytest.raises(TypeError):
        # Passing an integer instead of an iterable of futures should raise TypeError
        cancel(123)  # type: ignore[arg-type]
