import httpcore
import pytest

import httpx
from httpx._transports.default import map_httpcore_exceptions


def test_no_exception_passes_through():
    with map_httpcore_exceptions():
        x = 1 + 1
    assert x == 2


@pytest.mark.parametrize(
    "src,dst",
    [
        (httpcore.ConnectTimeout, httpx.ConnectTimeout),
        (httpcore.ReadTimeout, httpx.ReadTimeout),
        (httpcore.WriteTimeout, httpx.WriteTimeout),
        (httpcore.PoolTimeout, httpx.PoolTimeout),
        (httpcore.ConnectError, httpx.ConnectError),
        (httpcore.ReadError, httpx.ReadError),
        (httpcore.WriteError, httpx.WriteError),
        (httpcore.ProxyError, httpx.ProxyError),
        (httpcore.UnsupportedProtocol, httpx.UnsupportedProtocol),
        (httpcore.RemoteProtocolError, httpx.RemoteProtocolError),
        (httpcore.LocalProtocolError, httpx.LocalProtocolError),
    ],
)
def test_specific_mapping(src, dst):
    with pytest.raises(dst) as exc_info:
        with map_httpcore_exceptions():
            raise src("boom")
    assert type(exc_info.value) is dst


def test_most_specific_mapping_chosen():
    with pytest.raises(httpx.ReadTimeout) as exc_info:
        with map_httpcore_exceptions():
            raise httpcore.ReadTimeout("slow")
    assert isinstance(exc_info.value, httpx.TimeoutException)


def test_generic_timeout_maps_to_timeout_exception():
    with pytest.raises(httpx.TimeoutException):
        with map_httpcore_exceptions():
            raise httpcore.TimeoutException("t")


def test_network_error_maps():
    with pytest.raises(httpx.NetworkError):
        with map_httpcore_exceptions():
            raise httpcore.NetworkError("n")


def test_message_preserved():
    with pytest.raises(httpx.ConnectError, match="connection refused"):
        with map_httpcore_exceptions():
            raise httpcore.ConnectError("connection refused")


def test_cause_is_original():
    original = httpcore.ReadError("r")
    with pytest.raises(httpx.ReadError) as exc_info:
        with map_httpcore_exceptions():
            raise original
    assert exc_info.value.__cause__ is original


def test_non_httpcore_exception_reraised_unchanged():
    with pytest.raises(ValueError, match="plain"):
        with map_httpcore_exceptions():
            raise ValueError("plain")


def test_key_error_reraised():
    with pytest.raises(KeyError):
        with map_httpcore_exceptions():
            {}["missing"]


def test_subclass_of_httpcore_exception_mapped():
    class MyReadError(httpcore.ReadError):
        pass

    with pytest.raises(httpx.ReadError):
        with map_httpcore_exceptions():
            raise MyReadError("sub")


def test_reusable_multiple_times():
    for _ in range(3):
        with pytest.raises(httpx.WriteError):
            with map_httpcore_exceptions():
                raise httpcore.WriteError("w")


def test_empty_message():
    with pytest.raises(httpx.ConnectError) as exc_info:
        with map_httpcore_exceptions():
            raise httpcore.ConnectError()
    assert str(exc_info.value) == ""
