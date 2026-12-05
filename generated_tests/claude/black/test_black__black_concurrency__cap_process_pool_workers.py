import sys

import pytest

from black.concurrency import cap_process_pool_workers


@pytest.mark.parametrize("workers", [1, 4, 60, 61, 1000])
def test_non_windows_unchanged(monkeypatch, workers):
    monkeypatch.setattr(sys, "platform", "linux")
    assert cap_process_pool_workers(workers) == workers


def test_darwin_unchanged(monkeypatch):
    monkeypatch.setattr(sys, "platform", "darwin")
    assert cap_process_pool_workers(128) == 128


@pytest.mark.parametrize("workers", [1, 8, 59, 60])
def test_windows_below_or_at_cap_unchanged(monkeypatch, workers):
    monkeypatch.setattr(sys, "platform", "win32")
    assert cap_process_pool_workers(workers) == workers


@pytest.mark.parametrize("workers", [61, 100, 10_000])
def test_windows_capped_at_60(monkeypatch, workers):
    monkeypatch.setattr(sys, "platform", "win32")
    assert cap_process_pool_workers(workers) == 60


def test_zero_and_negative(monkeypatch):
    monkeypatch.setattr(sys, "platform", "win32")
    assert cap_process_pool_workers(0) == 0
    assert cap_process_pool_workers(-1) == -1
    monkeypatch.setattr(sys, "platform", "linux")
    assert cap_process_pool_workers(0) == 0


def test_windows_non_number_raises(monkeypatch):
    monkeypatch.setattr(sys, "platform", "win32")
    with pytest.raises(TypeError):
        cap_process_pool_workers("10")


def test_non_windows_returns_input_as_is(monkeypatch):
    monkeypatch.setattr(sys, "platform", "linux")
    sentinel = object()
    assert cap_process_pool_workers(sentinel) is sentinel


def test_missing_argument_raises():
    with pytest.raises(TypeError):
        cap_process_pool_workers()
