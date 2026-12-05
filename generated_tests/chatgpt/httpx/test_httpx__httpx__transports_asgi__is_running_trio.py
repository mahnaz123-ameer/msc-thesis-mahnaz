from httpx._transports.asgi import is_running_trio
import json
import pytest


def test_is_running_trio_01_normal_example():
    result = is_running_trio()
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'
