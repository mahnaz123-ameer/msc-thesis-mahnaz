from httpx._transports.default import map_httpcore_exceptions
import pytest


def test_map_httpcore_exceptions_01_baseline_example():
    result = map_httpcore_exceptions()
    assert type(result).__name__ == '_GeneratorContextManager'
