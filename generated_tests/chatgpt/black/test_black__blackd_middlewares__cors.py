import pytest
from aiohttp import web
from aiohttp.test_utils import make_mocked_request
from unittest.mock import AsyncMock

from blackd.middlewares import cors


@pytest.fixture
def allow_origins():
    return {"http://localhost:3000", "https://example.com"}


@pytest.fixture
def middleware_instance(allow_origins):
    return cors(
        allow_headers=["Content-Type", "Authorization"],
        allow_origins=allow_origins,
        expose_headers=["X-Custom-Header", "X-Request-ID"],
    )


@pytest.mark.asyncio
async def test_request_without_origin_calls_handler(middleware_instance):
    request = make_mocked_request("GET", "/")
    handler = AsyncMock(return_value=web.Response(text="OK"))

    response = await middleware_instance(request, handler)

    handler.assert_awaited_once_with(request)
    assert response.text == "OK"
    assert "Access-Control-Allow-Origin" not in response.headers


@pytest.mark.asyncio
async def test_request_with_empty_origin_calls_handler(middleware_instance):
    request = make_mocked_request("GET", "/", headers={"Origin": ""})
    handler = AsyncMock(return_value=web.Response(text="OK"))

    response = await middleware_instance(request, handler)

    handler.assert_awaited_once_with(request)
    assert "Access-Control-Allow-Origin" not in response.headers


@pytest.mark.asyncio
async def test_request_with_allowed_origin_adds_cors_headers(middleware_instance):
    request = make_mocked_request(
        "GET", "/", headers={"Origin": "http://localhost:3000"}
    )
    handler = AsyncMock(return_value=web.Response(text="OK"))

    response = await middleware_instance(request, handler)

    handler.assert_awaited_once_with(request)
    assert response.headers["Access-Control-Allow-Origin"] == "http://localhost:3000"
    assert response.headers["Access-Control-Expose-Headers"] == (
        "X-Custom-Header, X-Request-ID"
    )


@pytest.mark.asyncio
async def test_request_with_disallowed_origin_returns_403(middleware_instance):
    request = make_mocked_request(
        "GET", "/", headers={"Origin": "https://malicious.com"}
    )
    handler = AsyncMock(return_value=web.Response(text="OK"))

    response = await middleware_instance(request, handler)

    assert response.status == 403
    assert response.text == "CORS origin is not allowed"
    handler.assert_not_awaited()


@pytest.mark.asyncio
async def test_disallowed_origin_does_not_add_cors_headers(middleware_instance):
    request = make_mocked_request(
        "GET", "/", headers={"Origin": "https://malicious.com"}
    )
    handler = AsyncMock(return_value=web.Response(text="OK"))

    response = await middleware_instance(request, handler)

    assert "Access-Control-Allow-Origin" not in response.headers
    assert "Access-Control-Expose-Headers" not in response.headers


@pytest.mark.asyncio
async def test_allowed_origin_options_request_adds_cors_headers(
    middleware_instance,
):
    request = make_mocked_request(
        "OPTIONS",
        "/",
        headers={"Origin": "https://example.com"},
    )
    handler = AsyncMock(return_value=web.Response(text="OK"))

    response = await middleware_instance(request, handler)

    handler.assert_awaited_once_with(request)
    assert response.headers["Access-Control-Allow-Origin"] == "https://example.com"
    assert response.headers["Access-Control-Allow-Headers"] == (
        "Content-Type, Authorization"
    )
    assert response.headers["Access-Control-Allow-Methods"] == "OPTIONS, POST"


@pytest.mark.asyncio
async def test_preflight_request_does_not_call_handler(middleware_instance):
    request = make_mocked_request(
        "OPTIONS",
        "/",
        headers={
            "Origin": "https://example.com",
            "Access-Control-Request-Method": "POST",
        },
    )
    handler = AsyncMock(return_value=web.Response(text="OK"))

    response = await middleware_instance(request, handler)

    handler.assert_not_awaited()
    assert response.status == 200
    assert response.headers["Access-Control-Allow-Origin"] == "https://example.com"
    assert response.headers["Access-Control-Allow-Headers"] == (
        "Content-Type, Authorization"
    )
    assert response.headers["Access-Control-Allow-Methods"] == "OPTIONS, POST"


@pytest.mark.asyncio
async def test_preflight_request_returns_stream_response(middleware_instance):
    request = make_mocked_request(
        "OPTIONS",
        "/",
        headers={
            "Origin": "https://example.com",
            "Access-Control-Request-Method": "POST",
        },
    )
    handler = AsyncMock()

    response = await middleware_instance(request, handler)

    assert isinstance(response, web.StreamResponse)
    assert not isinstance(response, web.Response)
    handler.assert_not_awaited()


@pytest.mark.asyncio
async def test_options_request_without_preflight_header_calls_handler(
    middleware_instance,
):
    request = make_mocked_request(
        "OPTIONS",
        "/",
        headers={"Origin": "https://example.com"},
    )
    handler = AsyncMock(return_value=web.Response(text="OK"))

    response = await middleware_instance(request, handler)

    handler.assert_awaited_once_with(request)
    assert response.headers["Access-Control-Allow-Origin"] == "https://example.com"
    assert response.headers["Access-Control-Allow-Headers"] == (
        "Content-Type, Authorization"
    )
    assert response.headers["Access-Control-Allow-Methods"] == "OPTIONS, POST"


@pytest.mark.asyncio
async def test_non_options_request_does_not_add_allow_headers(middleware_instance):
    request = make_mocked_request(
        "POST",
        "/",
        headers={"Origin": "https://example.com"},
    )
    handler = AsyncMock(return_value=web.Response(text="OK"))

    response = await middleware_instance(request, handler)

    assert "Access-Control-Allow-Headers" not in response.headers
    assert "Access-Control-Allow-Methods" not in response.headers


@pytest.mark.asyncio
async def test_post_request_with_allowed_origin(middleware_instance):
    request = make_mocked_request(
        "POST",
        "/",
        headers={"Origin": "http://localhost:3000"},
    )
    handler = AsyncMock(return_value=web.Response(text="Created", status=201))

    response = await middleware_instance(request, handler)

    handler.assert_awaited_once_with(request)
    assert response.status == 201
    assert response.text == "Created"
    assert response.headers["Access-Control-Allow-Origin"] == (
        "http://localhost:3000"
    )


@pytest.mark.asyncio
async def test_expose_headers_empty():
    middleware_instance = cors(
        allow_headers=[],
        allow_origins={"https://example.com"},
        expose_headers=[],
    )
    request = make_mocked_request(
        "GET", "/", headers={"Origin": "https://example.com"}
    )
    handler = AsyncMock(return_value=web.Response(text="OK"))

    response = await middleware_instance(request, handler)

    assert "Access-Control-Expose-Headers" not in response.headers


@pytest.mark.asyncio
async def test_allow_headers_empty():
    middleware_instance = cors(
        allow_headers=[],
        allow_origins={"https://example.com"},
        expose_headers=[],
    )
    request = make_mocked_request(
        "OPTIONS",
        "/",
        headers={"Origin": "https://example.com"},
    )
    handler = AsyncMock(return_value=web.Response(text="OK"))

    response = await middleware_instance(request, handler)

    assert response.headers["Access-Control-Allow-Headers"] == ""
    assert response.headers["Access-Control-Allow-Methods"] == "OPTIONS, POST"


@pytest.mark.asyncio
async def test_expose_headers_are_joined_correctly():
    middleware_instance = cors(
        allow_headers=[],
        allow_origins={"https://example.com"},
        expose_headers=["X-One", "X-Two", "X-Three"],
    )
    request = make_mocked_request(
        "GET", "/", headers={"Origin": "https://example.com"}
    )
    handler = AsyncMock(return_value=web.Response())

    response = await middleware_instance(request, handler)

    assert response.headers["Access-Control-Expose-Headers"] == (
        "X-One, X-Two, X-Three"
    )


@pytest.mark.asyncio
async def test_allow_headers_are_joined_correctly():
    middleware_instance = cors(
        allow_headers=["X-One", "X-Two", "X-Three"],
        allow_origins={"https://example.com"},
        expose_headers=[],
    )
    request = make_mocked_request(
        "OPTIONS", "/", headers={"Origin": "https://example.com"}
    )
    handler = AsyncMock(return_value=web.Response())

    response = await middleware_instance(request, handler)

    assert response.headers["Access-Control-Allow-Headers"] == (
        "X-One, X-Two, X-Three"
    )


@pytest.mark.asyncio
async def test_origin_matching_is_exact():
    middleware_instance = cors(
        allow_headers=[],
        allow_origins={"https://example.com"},
        expose_headers=[],
    )
    request = make_mocked_request(
        "GET", "/", headers={"Origin": "https://example.com/"}
    )
    handler = AsyncMock(return_value=web.Response())

    response = await middleware_instance(request, handler)

    assert response.status == 403
    handler.assert_not_awaited()


@pytest.mark.asyncio
async def test_multiple_allowed_origins():
    middleware_instance = cors(
        allow_headers=[],
        allow_origins={"https://one.com", "https://two.com"},
        expose_headers=[],
    )

    for origin in ("https://one.com", "https://two.com"):
        request = make_mocked_request(
            "GET", "/", headers={"Origin": origin}
        )
        handler = AsyncMock(return_value=web.Response())

        response = await middleware_instance(request, handler)

        assert response.headers["Access-Control-Allow-Origin"] == origin
        handler.assert_awaited_once_with(request)


@pytest.mark.asyncio
async def test_empty_allowed_origins_rejects_any_origin():
    middleware_instance = cors(
        allow_headers=[],
        allow_origins=set(),
        expose_headers=[],
    )
    request = make_mocked_request(
        "GET", "/", headers={"Origin": "https://example.com"}
    )
    handler = AsyncMock(return_value=web.Response())

    response = await middleware_instance(request, handler)

    assert response.status == 403
    assert response.text == "CORS origin is not allowed"
    handler.assert_not_awaited()


@pytest.mark.asyncio
async def test_empty_allowed_origins_allows_request_without_origin():
    middleware_instance = cors(
        allow_headers=[],
        allow_origins=set(),
        expose_headers=[],
    )
    request = make_mocked_request("GET", "/")
    handler = AsyncMock(return_value=web.Response(text="OK"))

    response = await middleware_instance(request, handler)

    handler.assert_awaited_once_with(request)
    assert response.status == 200


@pytest.mark.asyncio
async def test_response_headers_preserve_existing_headers(middleware_instance):
    request = make_mocked_request(
        "GET", "/", headers={"Origin": "https://example.com"}
    )
    original_response = web.Response(
        text="OK",
        headers={"X-Existing": "existing-value"},
    )
    handler = AsyncMock(return_value=original_response)

    response = await middleware_instance(request, handler)

    assert response.headers["X-Existing"] == "existing-value"
    assert response.headers["Access-Control-Allow-Origin"] == "https://example.com"


@pytest.mark.asyncio
async def test_handler_response_status_is_preserved(middleware_instance):
    request = make_mocked_request(
        "GET", "/", headers={"Origin": "https://example.com"}
    )
    handler = AsyncMock(
        return_value=web.Response(status=202, text="Accepted")
    )

    response = await middleware_instance(request, handler)

    assert response.status == 202
    assert response.text == "Accepted"


@pytest.mark.asyncio
async def test_handler_exception_is_propagated(middleware_instance):
    request = make_mocked_request(
        "GET", "/", headers={"Origin": "https://example.com"}
    )
    handler = AsyncMock(side_effect=RuntimeError("handler failed"))

    with pytest.raises(RuntimeError, match="handler failed"):
        await middleware_instance(request, handler)


@pytest.mark.asyncio
async def test_invalid_origin_is_rejected(middleware_instance):
    request = make_mocked_request(
        "GET", "/", headers={"Origin": "null"}
    )
    handler = AsyncMock(return_value=web.Response())

    response = await middleware_instance(request, handler)

    assert response.status == 403
    handler.assert_not_awaited()


@pytest.mark.asyncio
async def test_origin_with_different_case_is_rejected(middleware_instance):
    request = make_mocked_request(
        "GET", "/", headers={"Origin": "HTTPS://EXAMPLE.COM"}
    )
    handler = AsyncMock(return_value=web.Response())

    response = await middleware_instance(request, handler)

    assert response.status == 403
    handler.assert_not_awaited()


def test_cors_returns_middleware():
    middleware_instance = cors(
        allow_headers=[],
        allow_origins=set(),
        expose_headers=[],
    )

    assert callable(middleware_instance)


def test_cors_accepts_tuple_configuration():
    middleware_instance = cors(
        allow_headers=("Content-Type", "Authorization"),
        allow_origins=("https://example.com",),
        expose_headers=("X-Custom",),
    )

    assert callable(middleware_instance)


def test_cors_accepts_generator_headers():
    middleware_instance = cors(
        allow_headers=(header for header in ["Content-Type"]),
        allow_origins={"https://example.com"},
        expose_headers=(header for header in ["X-Custom"]),
    )

    assert callable(middleware_instance)


def test_cors_requires_keyword_arguments():
    with pytest.raises(TypeError):
        cors(
            ["Content-Type"],
            {"https://example.com"},
            ["X-Custom"],
        )


def test_cors_missing_required_argument():
    with pytest.raises(TypeError):
        cors(
            allow_headers=[],
            allow_origins={"https://example.com"},
        )


def test_cors_rejects_unknown_keyword_argument():
    with pytest.raises(TypeError):
        cors(
            allow_headers=[],
            allow_origins={"https://example.com"},
            expose_headers=[],
            unknown_argument=True,
        )
