import httpcore
import httpx
import pytest
from httpx._transports.default import map_httpcore_exceptions


def test_map_httpcore_exceptions_no_exception():
    with map_httpcore_exceptions():
        x = 1 + 1
    assert x == 2


def test_map_httpcore_exceptions_maps_most_specific():
    with pytest.raises(httpx.ReadTimeout, match="timed out"):
        with map_httpcore_exceptions():
            raise httpcore.ReadTimeout("timed out")


def test_map_httpcore_exceptions_maps_connect_error():
    with pytest.raises(httpx.ConnectError, match="refused"):
        with map_httpcore_exceptions():
            raise httpcore.ConnectError("refused")


def test_map_httpcore_exceptions_unmapped_passes_through():
    with pytest.raises(ValueError, match="other"):
        with map_httpcore_exceptions():
            raise ValueError("other")
