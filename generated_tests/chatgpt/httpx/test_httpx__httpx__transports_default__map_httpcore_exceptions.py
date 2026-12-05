import pytest
import httpcore, httpx
from httpx._transports.default import map_httpcore_exceptions
def test_maps_connect_error():
    with pytest.raises(httpx.ConnectError):
        with map_httpcore_exceptions(): raise httpcore.ConnectError("connect")
def test_maps_read_timeout():
    with pytest.raises(httpx.ReadTimeout):
        with map_httpcore_exceptions(): raise httpcore.ReadTimeout("timeout")
def test_maps_write_timeout():
    with pytest.raises(httpx.WriteTimeout):
        with map_httpcore_exceptions(): raise httpcore.WriteTimeout("timeout")
def test_maps_pool_timeout():
    with pytest.raises(httpx.PoolTimeout):
        with map_httpcore_exceptions(): raise httpcore.PoolTimeout("pool")
def test_maps_network_error():
    with pytest.raises(httpx.NetworkError):
        with map_httpcore_exceptions(): raise httpcore.NetworkError("network")
def test_mapped_error_preserves_message():
    with pytest.raises(httpx.ConnectError,match="hello"):
        with map_httpcore_exceptions(): raise httpcore.ConnectError("hello")
def test_mapped_error_chains_original():
    try:
        with map_httpcore_exceptions(): raise httpcore.ConnectError("chain")
    except httpx.ConnectError as exc: assert isinstance(exc.__cause__,httpcore.ConnectError)
def test_unrelated_exception_passes_through():
    with pytest.raises(ValueError,match="mine"):
        with map_httpcore_exceptions(): raise ValueError("mine")
def test_successful_block_returns_normally():
    with map_httpcore_exceptions(): value=7
    assert value == 7
def test_nested_mapped_block():
    with pytest.raises(httpx.ConnectError):
        with map_httpcore_exceptions():
            with map_httpcore_exceptions(): raise httpcore.ConnectError("nested")
