import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock, patch
import pytest

from blackd.middlewares import cors


def _make_request(method: str = "POST", headers: dict[str, str] | None = None):
    return SimpleNamespace(method=method, headers=headers or {})


def _make_response(status: int = 200, text: str = ""):
    return SimpleNamespace(status=status, text=text, headers={})


def test_cors_no_origin_header_delegates_directly_to_handler():
    mw = cors(
        allow_headers=["Content-Type"],
        allow_origins={"https://example.com"},
        expose_headers=["X-Custom"],
    )
    req = _make_request(method="POST", headers={})
    expected_resp = _make_response(200, "ok")
    handler = AsyncMock(return_value=expected_resp)

    resp = asyncio.run(mw(req, handler))

    assert resp is expected_resp
    handler.assert_awaited_once_with(req)
    assert resp.headers == {}


def test_cors_disallowed_origin_returns_403_without_calling_handler():
    mw = cors(
        allow_headers=["Content-Type"],
        allow_origins={"https://allowed.example"},
        expose_headers=["X-Expose"],
    )
    req = _make_request(method="POST", headers={"Origin": "https://evil.example"})
    handler = AsyncMock()
    fake_response = _make_response(403, "CORS origin is not allowed")

    with patch("blackd.middlewares.web.Response", return_value=fake_response) as resp_cls:
        resp = asyncio.run(mw(req, handler))

    assert resp is fake_response
    assert resp.status == 403
    assert resp.text == "CORS origin is not allowed"
    resp_cls.assert_called_once_with(status=403, text="CORS origin is not allowed")
    handler.assert_not_awaited()


def test_cors_allowed_post_sets_allow_and_expose_headers():
    mw = cors(
        allow_headers=["Content-Type", "X-Token"],
        allow_origins=["https://app.example"],
        expose_headers=["X-Request-Id", "X-Rate-Limit"],
    )
    req = _make_request(method="POST", headers={"Origin": "https://app.example"})
    backend_resp = _make_response(200, "formatted")
    handler = AsyncMock(return_value=backend_resp)

    resp = asyncio.run(mw(req, handler))

    assert resp is backend_resp
    assert resp.headers["Access-Control-Allow-Origin"] == "https://app.example"
    assert resp.headers["Access-Control-Expose-Headers"] == "X-Request-Id, X-Rate-Limit"
    assert "Access-Control-Allow-Headers" not in resp.headers
    assert "Access-Control-Allow-Methods" not in resp.headers
    handler.assert_awaited_once_with(req)


def test_cors_preflight_options_uses_stream_response_and_skips_handler():
    mw = cors(
        allow_headers=["Content-Type", "Authorization"],
        allow_origins={"https://app.example"},
        expose_headers=[],
    )
    req = _make_request(
        method="OPTIONS",
        headers={
            "Origin": "https://app.example",
            "Access-Control-Request-Method": "POST",
        },
    )
    handler = AsyncMock()
    stream_resp = _make_response(200)

    with patch("blackd.middlewares.StreamResponse", return_value=stream_resp) as sr_cls:
        resp = asyncio.run(mw(req, handler))

    assert resp is stream_resp
    sr_cls.assert_called_once_with()
    handler.assert_not_awaited()
    assert resp.headers["Access-Control-Allow-Origin"] == "https://app.example"
    assert resp.headers["Access-Control-Allow-Headers"] == "Content-Type, Authorization"
    assert resp.headers["Access-Control-Allow-Methods"] == "OPTIONS, POST"
    assert "Access-Control-Expose-Headers" not in resp.headers


def test_cors_options_without_request_method_calls_handler():
    mw = cors(
        allow_headers=[],
        allow_origins={"https://app.example"},
        expose_headers=["X-Info"],
    )
    req = _make_request(method="OPTIONS", headers={"Origin": "https://app.example"})
    handler_resp = _make_response(204)
    handler = AsyncMock(return_value=handler_resp)

    resp = asyncio.run(mw(req, handler))

    assert resp is handler_resp
    handler.assert_awaited_once_with(req)
    assert resp.headers["Access-Control-Allow-Origin"] == "https://app.example"
    assert resp.headers["Access-Control-Expose-Headers"] == "X-Info"
    assert resp.headers["Access-Control-Allow-Headers"] == ""
    assert resp.headers["Access-Control-Allow-Methods"] == "OPTIONS, POST"


def test_cors_invalid_inputs_raise_expected_exceptions():
    mw_unhashable = cors(
        allow_headers=["Content-Type"],
        allow_origins=[{"unhashable": 1}],  # type: ignore[list-item]
        expose_headers=[],
    )
    req = _make_request(method="POST", headers={"Origin": "https://app.example"})
    handler = AsyncMock()

    with pytest.raises(TypeError):
        asyncio.run(mw_unhashable(req, handler))

    mw_bad_headers = cors(
        allow_headers=None,  # type: ignore[arg-type]
        allow_origins={"https://app.example"},
        expose_headers=[],
    )
    options_req = _make_request(
        method="OPTIONS",
        headers={
            "Origin": "https://app.example",
            "Access-Control-Request-Method": "POST",
        },
    )
    with (
        patch("blackd.middlewares.StreamResponse", return_value=_make_response()),
        pytest.raises(TypeError),
    ):
        asyncio.run(mw_bad_headers(options_req, MagicMock()))
