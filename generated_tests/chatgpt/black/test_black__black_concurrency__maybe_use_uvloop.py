from black.concurrency import maybe_use_uvloop
import json
import pytest


def test_maybe_use_uvloop_01_normal_example():
    result = maybe_use_uvloop()
    assert type(result).__name__ == '_UnixSelectorEventLoop'
