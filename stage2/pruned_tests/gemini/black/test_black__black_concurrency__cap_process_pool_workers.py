import sys
from unittest import mock
import pytest

from black.concurrency import cap_process_pool_workers


def test_cap_process_pool_workers_non_win32():
    """On non-Windows platforms, the worker count should remain unchanged."""
    with mock.patch("sys.platform", "linux"):
        assert cap_process_pool_workers(4) == 4
        assert cap_process_pool_workers(60) == 60
        assert cap_process_pool_workers(100) == 100


def test_cap_process_pool_workers_win32_below_limit():
    """On Windows, worker counts below or equal to 60 should remain unchanged."""
    with mock.patch("sys.platform", "win32"):
        assert cap_process_pool_workers(1) == 1
        assert cap_process_pool_workers(4) == 4
        assert cap_process_pool_workers(60) == 60


def test_cap_process_pool_workers_win32_above_limit():
    """On Windows, worker counts above 60 should be capped at 60."""
    with mock.patch("sys.platform", "win32"):
        assert cap_process_pool_workers(61) == 60
        assert cap_process_pool_workers(100) == 60
        assert cap_process_pool_workers(1000) == 60


def test_cap_process_pool_workers_edge_zero_and_negative():
    """Edge cases like zero or negative worker counts should be handled correctly."""
    with mock.patch("sys.platform", "win32"):
        assert cap_process_pool_workers(0) == 0
        assert cap_process_pool_workers(-5) == -5

    with mock.patch("sys.platform", "darwin"):
        assert cap_process_pool_workers(0) == 0
        assert cap_process_pool_workers(-5) == -5
