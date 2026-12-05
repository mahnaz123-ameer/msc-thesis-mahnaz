import asyncio
import inspect
from types import SimpleNamespace

import pytest

from blackd.middlewares import cors


# ---------- Helpers ----------

ALLOWED = "https://allowed.example"


class FakeHandler:
    """Async handler that records calls and returns a simple response."""

    def __init__(self, status=200):
        self.calls = []
        self.status = status

    async def __call__(self, request):
        self.calls.append(request)
        return SimpleNamespace(status=self.status, headers={})


def make_request(method="POST", origin=None, **extra_headers):
    headers = dict(extra_headers)
    if origin is not None:
        headers["Origin"] = origin
    return SimpleNamespace(method=method, headers=headers)


def make_middleware(
    allow_headers=("X-Line-Length", "X-Fast-Or-Safe"),
    allow_origins=(ALLOWED,),
    expose_headers=("X-Black-Version",),
):
    return cors(
        allow_headers=allow_headers,
        allow_origins=allow_origins,
        expose_headers=expose_headers,
    )


def call(middleware, request, handler):
    return asyncio.run(middleware(request, handler))


PREFLIGHT = {"Access-Control-Request-Method": "POST"}


# ---------- Factory ----------

def test_returns_callable_middleware():
    mw = make_middleware()
    assert callable(mw)
    assert inspect.iscoroutinefunction(mw)


def test_marked_as_new_style_middleware():
    assert getattr(make_middleware(), "__middleware_version__", None) == 1


def test_arguments_are_keyword_only():
    with pytest.raises(TypeError):
        cors(["X"], [ALLOWED], ["Y"])


def test_all_arguments_required():
    with pytest.raises(TypeError):
        cors(allow_headers=[], allow_origins=[])


def test_each_call_returns_new_middleware():
    assert make_middleware() is not make_middleware()


# ---------- No Origin header ----------

def test_request_without_origin_passes_through():
    handler = FakeHandler()
    request = make_request()
    resp = call(make_middleware(), request, handler)
    assert handler.calls == [request]
    assert resp.headers == {}


def test_empty_origin_passes_through():
    handler = FakeHandler()
    resp = call(make_middleware(), make_request(origin=""), handler)
    assert len(handler.calls) == 1
    assert "Access-Control-Allow-Origin" not in resp.headers


def test_options_without_origin_passes_through():
    handler = FakeHandler()
    resp = call(make_middleware(), make_request("OPTIONS", **PREFLIGHT), handler)
    assert len(handler.calls) == 1
    assert resp.headers == {}


def test_handler_response_returned_unchanged_without_origin():
    handler = FakeHandler(status=418)
    resp = call(make_middleware(), make_request(), handler)
    assert resp.status == 418


# ---------- Disallowed origin ----------

def test_disallowed_origin_gets_403():
    handler = FakeHandler()
    resp = call(make_middleware(), make_request(origin="https://evil.example"), handler)
    assert resp.status == 403
    assert resp.text == "CORS origin is not allowed"


def test_disallowed_origin_does_not_call_handler():
    handler = FakeHandler()
    call(make_middleware(), make_request(origin="https://evil.example"), handler)
    assert handler.calls == []


def test_disallowed_origin_has_no_cors_headers():
    resp = call(make_middleware(), make_request(origin="https://evil.example"), FakeHandler())
    assert "Access-Control-Allow-Origin" not in resp.headers


def test_disallowed_preflight_gets_403():
    req = make_request("OPTIONS", origin="https://evil.example", **PREFLIGHT)
    resp = call(make_middleware(), req, FakeHandler())
    assert resp.status == 403


def test_origin_matching_is_exact():
    for origin in (ALLOWED + "/", ALLOWED.upper(), "http://allowed.example"):
        resp = call(make_middleware(), make_request(origin=origin), FakeHandler())
        assert resp.status == 403, origin


def test_empty_allow_origins_rejects_everything():
    mw = make_middleware(allow_origins=())
    resp = call(mw, make_request(origin=ALLOWED), FakeHandler())
    assert resp.status == 403


def test_wildcard_is_not_special():
    mw = make_middleware(allow_origins=("*",))
    resp = call(mw, make_request(origin=ALLOWED), FakeHandler())
    assert resp.status == 403


# ---------- Allowed origin, simple request ----------

def test_allowed_post_calls_handler():
    handler = FakeHandler()
    request = make_request(origin=ALLOWED)
    call(make_middleware(), request, handler)
    assert handler.calls == [request]


def test_allowed_post_sets_allow_origin():
    resp = call(make_middleware(), make_request(origin=ALLOWED), FakeHandler())
    assert resp.headers["Access-Control-Allow-Origin"] == ALLOWED


def test_allowed_post_sets_expose_headers():
    mw = make_middleware(expose_headers=("X-Black-Version", "X-Other"))
    resp = call(mw, make_request(origin=ALLOWED), FakeHandler())
    assert resp.headers["Access-Control-Expose-Headers"] == "X-Black-Version, X-Other"


def test_allowed_post_has_no_allow_headers_or_methods():
    resp = call(make_middleware(), make_request(origin=ALLOWED), FakeHandler())
    assert "Access-Control-Allow-Headers" not in resp.headers
    assert "Access-Control-Allow-Methods" not in resp.headers


def test_empty_expose_headers_not_set():
    mw = make_middleware(expose_headers=())
    resp = call(mw, make_request(origin=ALLOWED), FakeHandler())
    assert "Access-Control-Expose-Headers" not in resp.headers


def test_handler_status_preserved_for_allowed_origin():
    resp = call(make_middleware(), make_request(origin=ALLOWED), FakeHandler(status=400))
    assert resp.status == 400


def test_one_of_several_allowed_origins():
    other = "https://second.example"
    mw = make_middleware(allow_origins={ALLOWED, other})
    resp = call(mw, make_request(origin=other), FakeHandler())
    assert resp.headers["Access-Control-Allow-Origin"] == other


@pytest.mark.parametrize("method", ["GET", "PUT", "DELETE", "post"])
def test_other_methods_are_not_treated_as_options(method):
    resp = call(make_middleware(), make_request(method, origin=ALLOWED), FakeHandler())
    assert resp.headers["Access-Control-Allow-Origin"] == ALLOWED
    assert "Access-Control-Allow-Methods" not in resp.headers


# ---------- OPTIONS without preflight header ----------

def test_options_without_request_method_calls_handler():
    handler = FakeHandler()
    call(make_middleware(), make_request("OPTIONS", origin=ALLOWED), handler)
    assert len(handler.calls) == 1


def test_options_without_request_method_sets_all_headers():
    resp = call(make_middleware(), make_request("OPTIONS", origin=ALLOWED), FakeHandler())
    assert resp.headers["Access-Control-Allow-Origin"] == ALLOWED
    assert resp.headers["Access-Control-Expose-Headers"] == "X-Black-Version"
    assert resp.headers["Access-Control-Allow-Headers"] == "X-Line-Length, X-Fast-Or-Safe"
    assert resp.headers["Access-Control-Allow-Methods"] == "OPTIONS, POST"


# ---------- Preflight ----------

def test_preflight_does_not_call_handler():
    handler = FakeHandler()
    call(make_middleware(), make_request("OPTIONS", origin=ALLOWED, **PREFLIGHT), handler)
    assert handler.calls == []


def test_preflight_returns_fresh_response_with_status_200():
    resp = call(
        make_middleware(), make_request("OPTIONS", origin=ALLOWED, **PREFLIGHT), FakeHandler(500)
    )
    assert resp.status == 200


def test_preflight_sets_cors_headers():
    resp = call(make_middleware(), make_request("OPTIONS", origin=ALLOWED, **PREFLIGHT), FakeHandler())
    assert resp.headers["Access-Control-Allow-Origin"] == ALLOWED
    assert resp.headers["Access-Control-Allow-Headers"] == "X-Line-Length, X-Fast-Or-Safe"
    assert resp.headers["Access-Control-Allow-Methods"] == "OPTIONS, POST"
    assert resp.headers["Access-Control-Expose-Headers"] == "X-Black-Version"


def test_preflight_with_empty_allow_headers():
    mw = make_middleware(allow_headers=())
    resp = call(mw, make_request("OPTIONS", origin=ALLOWED, **PREFLIGHT), FakeHandler())
    assert resp.headers["Access-Control-Allow-Headers"] == ""


def test_preflight_without_expose_headers():
    mw = make_middleware(expose_headers=[])
    resp = call(mw, make_request("OPTIONS", origin=ALLOWED, **PREFLIGHT), FakeHandler())
    assert "Access-Control-Expose-Headers" not in resp.headers


def test_preflight_request_method_value_is_irrelevant():
    req = make_request("OPTIONS", origin=ALLOWED, **{"Access-Control-Request-Method": ""})
    handler = FakeHandler()
    resp = call(make_middleware(), req, handler)
    assert handler.calls == []
    assert resp.headers["Access-Control-Allow-Methods"] == "OPTIONS, POST"


def test_allowed_methods_do_not_depend_on_request():
    req = make_request("OPTIONS", origin=ALLOWED, **{"Access-Control-Request-Method": "DELETE"})
    resp = call(make_middleware(), req, FakeHandler())
    assert resp.headers["Access-Control-Allow-Methods"] == "OPTIONS, POST"


def test_single_allow_header():
    mw = make_middleware(allow_headers=["X-Only"])
    resp = call(mw, make_request("OPTIONS", origin=ALLOWED, **PREFLIGHT), FakeHandler())
    assert resp.headers["Access-Control-Allow-Headers"] == "X-Only"


# ---------- Reuse ----------

def test_middleware_reusable_across_requests():
    mw = make_middleware()
    for _ in range(3):
        resp = call(mw, make_request("OPTIONS", origin=ALLOWED, **PREFLIGHT), FakeHandler())
        assert resp.headers["Access-Control-Allow-Headers"] == "X-Line-Length, X-Fast-Or-Safe"


def test_allowed_and_disallowed_requests_with_same_middleware():
    mw = make_middleware()
    ok = call(mw, make_request(origin=ALLOWED), FakeHandler())
    bad = call(mw, make_request(origin="https://evil.example"), FakeHandler())
    assert ok.headers["Access-Control-Allow-Origin"] == ALLOWED
    assert bad.status == 403


# ---------- Invalid inputs ----------

def test_handler_exception_propagates():
    async def failing(request):
        raise RuntimeError("boom")

    with pytest.raises(RuntimeError, match="boom"):
        call(make_middleware(), make_request(origin=ALLOWED), failing)


def test_handler_exception_propagates_without_origin():
    async def failing(request):
        raise ValueError("bad")

    with pytest.raises(ValueError):
        call(make_middleware(), make_request(), failing)


def test_none_allow_origins_raises_on_use():
    mw = make_middleware(allow_origins=None)
    with pytest.raises(TypeError):
        call(mw, make_request(origin=ALLOWED), FakeHandler())


def test_non_string_allow_headers_raise_on_options():
    mw = make_middleware(allow_headers=[1, 2])
    with pytest.raises(TypeError):
        call(mw, make_request("OPTIONS", origin=ALLOWED, **PREFLIGHT), FakeHandler())


def test_non_string_expose_headers_raise():
    mw = make_middleware(expose_headers=[1])
    with pytest.raises(TypeError):
        call(mw, make_request(origin=ALLOWED), FakeHandler())


def test_request_without_headers_attribute_raises():
    with pytest.raises(AttributeError):
        call(make_middleware(), SimpleNamespace(method="POST"), FakeHandler())


def test_non_async_handler_raises_type_error():
    def sync_handler(request):
        return SimpleNamespace(headers={})

    with pytest.raises(TypeError):
        call(make_middleware(), make_request(origin=ALLOWED), sync_handler)
