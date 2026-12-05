import asyncio

import pytest

from black.concurrency import cancel


class FakeTask:
    def __init__(self):
        self.cancelled = 0

    def cancel(self):
        self.cancelled += 1
        return True


def test_cancels_all_tasks(capsys):
    tasks = [FakeTask(), FakeTask(), FakeTask()]
    cancel(tasks)
    assert all(t.cancelled == 1 for t in tasks)


def test_prints_aborting_to_stderr(capsys):
    cancel([])
    captured = capsys.readouterr()
    assert "Aborting..." in captured.err
    assert captured.out == ""


def test_empty_iterable_ok(capsys):
    assert cancel([]) is None


def test_accepts_generator(capsys):
    tasks = [FakeTask(), FakeTask()]
    cancel(t for t in tasks)
    assert [t.cancelled for t in tasks] == [1, 1]


def test_real_asyncio_futures_cancelled(capsys):
    loop = asyncio.new_event_loop()
    try:
        futures = [loop.create_future() for _ in range(3)]
        cancel(futures)
        assert all(f.cancelled() for f in futures)
    finally:
        loop.close()


def test_already_done_future_not_affected(capsys):
    loop = asyncio.new_event_loop()
    try:
        done = loop.create_future()
        done.set_result(1)
        pending = loop.create_future()
        cancel([done, pending])
        assert done.result() == 1
        assert pending.cancelled()
    finally:
        loop.close()


def test_object_without_cancel_raises(capsys):
    with pytest.raises(AttributeError):
        cancel([object()])


def test_none_raises_type_error(capsys):
    with pytest.raises(TypeError):
        cancel(None)
